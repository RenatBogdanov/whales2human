#!/usr/bin/env python3
"""Independent post-hoc S05 audit of same-label inter-annotation intervals.

The source is one 2023 birth encounter split into 17 recording segments.
SegmentWhale is a local annotation label, not a verified caller identity.
This script reports descriptive counts only; segments are not independent
biological encounters and inter-annotation intervals are not proof of silence.
"""
import argparse
import csv
import hashlib
import json
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from statistics import median

S05_SHA256 = "a5be2fc8c5f35efd3b5f815de7c9fcd4791e1e1e1e7eda8c116e399372f1e5b7"
PMC_SUPPLEMENT_SHA256 = "b186685bc3d0eee0c188c21e47a23f57044bf6b973e6759e2e2777db8ddf4625"


def opening(gaps):
    """Independent copy of the project's eight-gap W01 opening gate."""
    q = gaps[:8]
    if len(q) < 8 or min(q) < .015 - 1e-8 or max(q[:2]) > .23 + 1e-7:
        return False
    k = 1 if q[1] > q[0] else 0
    pace = median(q[k + 1:k + 7] if q[k] >= .1 - 1e-10 else q[:6])
    return .030 <= pace <= .060


def load(path):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != S05_SHA256:
        raise SystemExit(f"S05 SHA-256 mismatch: {digest}")
    rows = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for index, row in enumerate(csv.DictReader(stream), start=2):
            gaps = [
                round(Decimal(row[f"ICI{i}"]) * 10**9) / 10**9
                for i in range(1, 40)
            ]
            while gaps and gaps[-1] == 0:
                gaps.pop()
            start = float(row["TfS"])
            rows.append({
                "source_row": index,
                "window": row["Recording"],
                "role": row["SegmentWhale"],
                "start": start,
                "gaps": [float(x) for x in gaps],
                "last": start + sum(gaps),
                "nclicks": len(gaps) + 1,
                "internal_zero": any(x == 0 for x in gaps[:-1]),
            })
    return rows


def classify(rows):
    for row in rows:
        gaps = row["gaps"]
        trigger_index = next(
            (i for i in range(7, len(gaps)) if gaps[i] >= .100), None
        )
        remaining = None if trigger_index is None else len(gaps) - trigger_index - 1
        eligible = opening(gaps)
        row["eligible"] = eligible
        row["trigger_index"] = trigger_index
        row["remaining"] = remaining
        if not eligible:
            row["kind"] = "ordinary"
        elif trigger_index is None:
            row["kind"] = "abstain"
        elif remaining <= 2:
            row["kind"] = "hit"
        else:
            row["kind"] = "miss3"
    return rows


def attach_lags(rows):
    streams = defaultdict(list)
    for row in rows:
        if row["role"] not in (None, ""):
            streams[(row["window"], row["role"])].append(row)
    anomalies = []
    for (window, role), stream in streams.items():
        stream.sort(key=lambda x: (x["start"], x["source_row"]))
        for current, following in zip(stream, stream[1:]):
            lag = following["start"] - current["last"]
            current["lag"] = lag if lag > 0 else None
            current["next_kind"] = following["kind"]
            current["next_nclicks"] = following["nclicks"]
            if lag <= 0:
                anomalies.append({
                    "recording": window, "label": role,
                    "source_row": current["source_row"], "lag_s": lag,
                })
        if stream:
            stream[-1]["lag"] = None
    return anomalies


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("s05", type=Path)
    parser.add_argument("--json", type=Path)
    parser.add_argument("--supplement-sha256", default=None)
    args = parser.parse_args()

    rows = classify(load(args.s05))
    anomalies = attach_lags(rows)

    kinds = {kind: sum(row["kind"] == kind for row in rows)
             for kind in ("hit", "miss3", "abstain", "ordinary")}
    triggered = kinds["hit"] + kinds["miss3"]

    baselines = defaultdict(list)
    for row in rows:
        if (row["nclicks"] >= 3 and row["kind"] in ("ordinary", "abstain")
                and row.get("lag") is not None):
            baselines[(row["window"], row["role"])].append(row["lag"])

    hit_pairs = []
    censored_hits = 0
    no_baseline_hits = 0
    for hit in (row for row in rows if row["kind"] == "hit"):
        if hit.get("lag") is None:
            censored_hits += 1
            continue
        base = baselines.get((hit["window"], hit["role"]), [])
        if not base:
            no_baseline_hits += 1
            continue
        base_median = median(base)
        hit_pairs.append({
            "row": hit, "baseline_s": base_median,
            "ratio": hit["lag"] / base_median,
        })

    non_hit_lags = [
        row["lag"] for row in rows
        if (row["nclicks"] >= 3 and row["kind"] in ("ordinary", "abstain")
            and row.get("lag") is not None)
    ]

    length_matched_ratios = []
    for hit in (row for row in rows if row["kind"] == "hit" and row.get("lag") is not None):
        pool = [
            row for row in rows
            if row["window"] == hit["window"] and row["role"] == hit["role"]
            and row["nclicks"] >= 3 and row["kind"] in ("ordinary", "abstain")
            and row.get("lag") is not None
        ]
        near = [row for row in pool if abs(row["nclicks"] - hit["nclicks"]) <= 2]
        if not near and pool:
            distance = min(abs(row["nclicks"] - hit["nclicks"]) for row in pool)
            near = [row for row in pool if abs(row["nclicks"] - hit["nclicks"]) == distance]
        if near:
            length_matched_ratios.append(
                hit["lag"] / median([row["lag"] for row in near])
            )

    role_window_ratios = defaultdict(list)
    for pair in hit_pairs:
        row = pair["row"]
        role_window_ratios[(row["window"], row["role"])].append(pair["ratio"])
    role_unit_medians = [median(values) for values in role_window_ratios.values()]

    leave_one_segment_out = {}
    for omitted in sorted({row["window"] for row in rows}):
        remaining_pairs = [pair for pair in hit_pairs if pair["row"]["window"] != omitted]
        remaining_units = [
            median(values) for (window, _), values in role_window_ratios.items()
            if window != omitted
        ]
        leave_one_segment_out[omitted] = {
            "scored_hit_pairs": len(remaining_pairs),
            "coda_weighted_median_ratio": median([pair["ratio"] for pair in remaining_pairs])
                if remaining_pairs else None,
            "role_window_units": len(remaining_units),
            "role_window_median_ratio": median(remaining_units) if remaining_units else None,
        }

    short = {}
    for threshold in (.3, .6, 1.0):
        short[str(threshold)] = {
            "hit": sum(pair["row"]["lag"] < threshold for pair in hit_pairs),
            "hit_n": len(hit_pairs),
            "non_hit": sum(value < threshold for value in non_hit_lags),
            "non_hit_n": len(non_hit_lags),
        }

    by_segment = {}
    for window in sorted({row["window"] for row in rows}):
        segment_pairs = [pair for pair in hit_pairs if pair["row"]["window"] == window]
        segment_rows = [row for row in rows if row["window"] == window]
        by_segment[window] = {
            "rows": len(segment_rows),
            "labels": len({row["role"] for row in segment_rows if row["role"] not in (None, "")}),
            "w01_hits": sum(row["kind"] == "hit" for row in segment_rows),
            "scored_hit_pairs": len(segment_pairs),
            "median_hit_lag_s": median([p["row"]["lag"] for p in segment_pairs]) if segment_pairs else None,
            "median_hit_baseline_ratio": median([p["ratio"] for p in segment_pairs]) if segment_pairs else None,
        }

    transitions = {"after_hit": {"next_hit": 0, "n": 0},
                   "after_non_hit": {"next_hit": 0, "n": 0}}
    for row in rows:
        if "next_kind" not in row:
            continue
        group = transitions["after_hit" if row["kind"] == "hit" else "after_non_hit"]
        group["n"] += 1
        if row["next_kind"] == "hit":
            group["next_hit"] += 1

    report = {
        "source_sha256": S05_SHA256,
        "official_pmc_supplement_sha256": args.supplement_sha256 or PMC_SUPPLEMENT_SHA256,
        "scope": "S05: one birth encounter on 2023-07-08, 17 recording segments",
        "unit": "same SegmentWhale annotation label within the same Recording segment",
        "row_count": len(rows),
        "segment_count": len({row["window"] for row in rows}),
        "label_count_within_segments": len({(row["window"], row["role"]) for row in rows}),
        "rows_with_missing_local_label": sum(row["role"] in (None, "") for row in rows),
        "internal_zero_gap_rows": sum(row["internal_zero"] for row in rows),
        "row_kinds": kinds,
        "w01_replay": {
            "eligible_rows": sum(kinds.values()) - kinds["ordinary"],
            "triggered_calls": triggered,
            "hits": kinds["hit"],
            "misses_3plus_remaining": kinds["miss3"],
            "abstentions": kinds["abstain"],
            "expected_project_scorer": "79/84",
        },
        "same_label_lag_audit": {
            "hit_rows": kinds["hit"],
            "hit_rows_censored_or_nonpositive": censored_hits,
            "hit_rows_without_nontrigger_baseline": no_baseline_hits,
            "scored_hit_pairs": len(hit_pairs),
            "positive_nonhit_intervals": len(non_hit_lags),
            "median_hit_lag_s": median([p["row"]["lag"] for p in hit_pairs]) if hit_pairs else None,
            "median_hit_to_role_baseline_ratio": median([p["ratio"] for p in hit_pairs]) if hit_pairs else None,
            "individual_hit_pairs_above_baseline": sum(p["ratio"] > 1 for p in hit_pairs),
            "individual_hit_pair_n": len(hit_pairs),
            "role_window_units": len(role_unit_medians),
            "role_window_median_ratio": median(role_unit_medians) if role_unit_medians else None,
            "role_window_units_above_one": sum(value > 1 for value in role_unit_medians),
            "role_window_unit_n": len(role_unit_medians),
            "length_matched": {
                "n": len(length_matched_ratios),
                "median_ratio": median(length_matched_ratios) if length_matched_ratios else None,
                "ratios_above_one": sum(value > 1 for value in length_matched_ratios),
            },
            "leave_one_segment_out": leave_one_segment_out,
            "short_lags": short,
            "short_hit_cases_lt_0_6_s": [
                {
                    "recording": pair["row"]["window"],
                    "label": pair["row"]["role"],
                    "source_row": pair["row"]["source_row"],
                    "start_s": pair["row"]["start"],
                    "clicks": pair["row"]["nclicks"],
                    "lag_s": pair["row"]["lag"],
                }
                for pair in hit_pairs if pair["row"]["lag"] < .6
            ],
            "next_coda_type_disjoint_counts": transitions,
            "nonpositive_same_label_transitions": len(anomalies),
        },
        "by_segment": by_segment,
        "claim_limit": (
            "S05 is one encounter. SegmentWhale is a local annotation label, not "
            "an established individual identity. A positive interval between rows "
            "is not proof of biological silence, hearing, response, or meaning. "
            "Seventeen segments are not seventeen independent encounters."
        ),
    }

    assert len(rows) == 5731, f"Unexpected S05 row count: {len(rows)}"
    assert report["segment_count"] == 17, report
    assert report["w01_replay"]["triggered_calls"] == 84, report
    assert report["w01_replay"]["hits"] == 79, report
    assert report["same_label_lag_audit"]["scored_hit_pairs"] == 77, report
    assert report["same_label_lag_audit"]["positive_nonhit_intervals"] == 5546, report
    assert report["same_label_lag_audit"]["short_lags"]["0.3"] == {
        "hit": 8, "hit_n": 77, "non_hit": 516, "non_hit_n": 5546
    }, report
    assert report["same_label_lag_audit"]["short_lags"]["0.6"] == {
        "hit": 15, "hit_n": 77, "non_hit": 939, "non_hit_n": 5546
    }, report

    text = json.dumps(report, indent=2)
    print(text)
    if args.json:
        args.json.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
