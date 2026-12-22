#!/usr/bin/env python3
"""Independent post-hoc audit of the S01 same-label ending-silence analysis.

This script does not identify whales or prove acoustic silence. It counts
inter-annotation intervals between rows carrying the same local label.
"""
import argparse
import csv
import hashlib
import json
import random
from collections import defaultdict
from pathlib import Path
from statistics import median

S01_SHA256 = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
PLAN_EXPECTED_TOTAL_CODAS = 2381
DATES = {
    "sw106a": "2014-04-16", "sw106b": "2014-04-16",
    "sw114a": "2014-04-24", "sw114b": "2014-04-24",
    "sw119a": "2014-04-29", "sw119b": "2014-04-29",
    "sw061b": "2015-03-02",
    "sw078a": "2015-03-19", "sw078b": "2015-03-19", "sw078c": "2015-03-19",
    "sw085a": "2015-03-26",
    "sw090a": "2015-03-31", "sw090b": "2015-03-31",
}
ALL_DATES = list(dict.fromkeys(DATES.values()))


def med(values):
    return median(values) if values else None


def opening(gaps):
    """Copied operationally from the project's published W01 opening rule."""
    q = gaps[:8]
    if len(q) < 8 or min(q) < .015 - 1e-8 or max(q[:2]) > .23 + 1e-7:
        return False
    k = 1 if q[1] > q[0] else 0
    pace = median(q[k + 1:k + 7] if q[k] >= .1 - 1e-10 else q[:6])
    return .030 <= pace <= .060


def load_rows(path):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != S01_SHA256:
        raise SystemExit(f"S01 SHA-256 mismatch: {digest}")
    rows = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            tag = row["REC"][:6]
            if tag not in DATES:
                continue
            n = int(row["nClicks"])
            if n < 1 or not row["Whale"]:
                continue
            gaps = [float(row[f"ICI{i}"]) for i in range(1, n)]
            start = float(row["TsTo"])
            rows.append({
                "window": row["REC"], "tag": tag, "day": DATES[tag],
                "role": row["Whale"], "n": n, "gaps": gaps,
                "start": start, "last": start + sum(gaps),
            })
    return rows


def apply_package_cross_tag_shape_dedup(rows):
    """The submitted package's same-day, different-tag, same-gap rule.

    Unlike closing.py, the package applies this to all development-date rows,
    not only W01-eligible >=9-click calls. That distinction is kept explicit.
    """
    seen = defaultdict(list)
    kept = []
    for row in rows:
        key = (row["day"], len(row["gaps"]))
        prior = seen[key]
        duplicate = any(
            old["tag"] != row["tag"]
            and max((abs(a - b) for a, b in zip(row["gaps"], old["gaps"])), default=0) < .002
            for old in prior
        )
        if duplicate:
            continue
        prior.append(row)
        kept.append(row)
    return kept


def classify(rows):
    for row in rows:
        gaps = row["gaps"]
        eligible = opening(gaps)
        trigger_index = next((i for i in range(7, len(gaps)) if gaps[i] >= .100), None)
        remaining = None if trigger_index is None else len(gaps) - trigger_index - 1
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


def find_cross_window_shape_matches(rows):
    """Find the disputed same-tag, different-window gap-shape matches."""
    seen = defaultdict(list)
    matches = []
    for row in rows:
        key = (row["tag"], len(row["gaps"]))
        for old in seen[key]:
            if old["window"] == row["window"]:
                continue
            if max((abs(a - b) for a, b in zip(row["gaps"], old["gaps"])), default=0) < .002:
                overlaps = max(old["start"], row["start"]) < min(old["last"], row["last"])
                matches.append({
                    "window_a": old["window"], "window_b": row["window"],
                    "start_a_s": old["start"], "start_b_s": row["start"],
                    "start_delta_s": abs(old["start"] - row["start"]),
                    "absolute_intervals_overlap": overlaps,
                })
        seen[key].append(row)
    return matches


def apply_disputed_cross_window_dedup(rows):
    """Reproduce the additional same-tag, different-window shape-only drop."""
    seen = defaultdict(list)
    kept = []
    removed = []
    for row in rows:
        key = (row["tag"], len(row["gaps"]))
        duplicate = any(
            old_window != row["window"]
            and max((abs(a - b) for a, b in zip(row["gaps"], old_gaps)), default=0) < .002
            for old_window, old_gaps in seen[key]
        )
        if duplicate:
            removed.append(row)
        else:
            seen[key].append((row["window"], row["gaps"]))
            kept.append(row)
    return kept, removed


def attach_same_label_lags(rows):
    streams = defaultdict(list)
    for row in rows:
        streams[(row["window"], row["role"])].append(row)
    anomalies = []
    for (window, role), stream in streams.items():
        stream.sort(key=lambda x: x["start"])
        for current, following in zip(stream, stream[1:]):
            lag = following["start"] - current["last"]
            current["lag"] = lag if lag > 0 else None
            current["next_kind"] = following["kind"]
            if lag <= 0:
                anomalies.append({
                    "window": window, "role": role,
                    "start_s": current["start"], "lag_s": lag,
                })
        if stream:
            stream[-1]["lag"] = None
    return anomalies


def same_label_followup_funnel(rows):
    """Count plan-eligible codas with a following same-label row in the same REC."""
    eligible = [row for row in rows if row["n"] >= 3]
    with_followup = [row for row in eligible if "next_kind" in row]
    positive = [row for row in eligible if row.get("lag") is not None]
    return {
        "at_least_3_clicks": len(eligible),
        "with_next_same_label_row": len(with_followup),
        "with_positive_same_label_interval": len(positive),
        "with_nonpositive_followup_interval": len(with_followup) - len(positive),
        "without_same_label_followup": len(eligible) - len(with_followup),
    }


def cluster_bootstrap(role_units_by_date, rounds=10000, seed=7):
    """Resample dates, then role-window units within each sampled date.

    A small LCG is used so the check can be reproduced without third-party
    libraries and the seed has the same result across Python versions.
    """
    state = seed

    def draw(n):
        nonlocal state
        state = (1664525 * state + 1013904223) % (2 ** 32)
        return int((state / (2 ** 32)) * n)

    samples = []
    for _ in range(rounds):
        values = []
        for _ in ALL_DATES:
            day = ALL_DATES[draw(len(ALL_DATES))]
            units = role_units_by_date.get(day, [])
            if units:
                for _ in units:
                    values.append(units[draw(len(units))])
        if values:
            samples.append(median(values))
    samples.sort()
    return [samples[int(.025 * len(samples))], samples[int(.975 * len(samples))]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("s01", type=Path)
    parser.add_argument("--json", type=Path)
    args = parser.parse_args()

    raw = load_rows(args.s01)
    rows = apply_package_cross_tag_shape_dedup(raw)
    classify(rows)
    disputed_matches = find_cross_window_shape_matches(rows)
    anomalies = attach_same_label_lags(rows)

    kinds = {kind: sum(row["kind"] == kind for row in rows)
             for kind in ("hit", "miss3", "abstain", "ordinary")}
    w01_triggered = kinds["hit"] + kinds["miss3"]

    baselines = defaultdict(list)
    for row in rows:
        if row["n"] >= 3 and row["kind"] in ("ordinary", "abstain") and row.get("lag"):
            baselines[(row["window"], row["role"])].append(row["lag"])

    hit_pairs = []
    censored_hits = 0
    no_baseline_hits = 0
    for hit in (r for r in rows if r["kind"] == "hit"):
        if not hit.get("lag"):
            censored_hits += 1
            continue
        baseline = baselines.get((hit["window"], hit["role"]), [])
        if not baseline:
            no_baseline_hits += 1
            continue
        base = median(baseline)
        hit_pairs.append({
            "row": hit, "baseline_s": base, "ratio": hit["lag"] / base,
            "delta_s": hit["lag"] - base,
        })

    role_window_ratios = defaultdict(list)
    for pair in hit_pairs:
        hit = pair["row"]
        role_window_ratios[(hit["day"], hit["window"], hit["role"])].append(pair["ratio"])

    units_by_date = defaultdict(list)
    for (day, window, role), ratios in role_window_ratios.items():
        units_by_date[day].append(median(ratios))
    all_units = [value for values in units_by_date.values() for value in values]

    non_hit_lags = [
        r["lag"] for r in rows
        if r["n"] >= 3 and r["kind"] in ("ordinary", "abstain") and r.get("lag")
    ]
    short_lags = {}
    for threshold in (.3, .6, 1.0):
        short_lags[str(threshold)] = {
            "hit": sum(p["row"]["lag"] < threshold for p in hit_pairs),
            "hit_n": len(hit_pairs),
            "non_hit": sum(value < threshold for value in non_hit_lags),
            "non_hit_n": len(non_hit_lags),
        }

    by_date = {}
    for day in ALL_DATES:
        pairs = [p for p in hit_pairs if p["row"]["day"] == day]
        units = units_by_date.get(day, [])
        by_date[day] = {
            "hit_pairs": len(pairs),
            "role_window_units": len(units),
            "role_window_median_ratio": med(units),
        }

    leave_one_date_out = {}
    for omitted in ALL_DATES:
        remaining = [v for day, values in units_by_date.items() if day != omitted for v in values]
        leave_one_date_out[omitted] = {
            "role_window_units": len(remaining),
            "median_ratio": med(remaining),
        }

    length_matched = []
    for pair in hit_pairs:
        hit = pair["row"]
        pool = [
            r for r in rows
            if r["window"] == hit["window"] and r["role"] == hit["role"]
            and r["n"] >= 3 and r["kind"] in ("ordinary", "abstain") and r.get("lag")
        ]
        near = [r for r in pool if abs(r["n"] - hit["n"]) <= 2]
        if not near and pool:
            distance = min(abs(r["n"] - hit["n"]) for r in pool)
            near = [r for r in pool if abs(r["n"] - hit["n"]) == distance]
        if near:
            length_matched.append(hit["lag"] / median([r["lag"] for r in near]))

    transitions = {"after_hit": {"next_hit": 0, "n": 0},
                   "after_non_hit": {"next_hit": 0, "n": 0}}
    for row in rows:
        if "next_kind" not in row:
            continue
        group = transitions["after_hit" if row["kind"] == "hit" else "after_non_hit"]
        group["n"] += 1
        if row["next_kind"] == "hit":
            group["next_hit"] += 1

    disputed_kept, disputed_removed = apply_disputed_cross_window_dedup(rows)
    disputed_lag_rows = [dict(row) for row in disputed_kept]
    for row in disputed_lag_rows:
        row.pop("lag", None)
        row.pop("next_kind", None)
    attach_same_label_lags(disputed_lag_rows)
    same_label_followup_package = same_label_followup_funnel(rows)
    same_label_followup_disputed = same_label_followup_funnel(disputed_lag_rows)

    removed_click_counts = defaultdict(int)
    for row in disputed_removed:
        removed_click_counts[str(row["n"])] += 1
    below_three_package = sum(row["n"] < 3 for row in rows)
    at_least_three_package = sum(row["n"] >= 3 for row in rows)
    below_three_disputed = sum(row["n"] < 3 for row in disputed_kept)
    at_least_three_disputed = sum(row["n"] >= 3 for row in disputed_kept)

    # Re-run the same-labelling lag calculation after reproducing the old
    # disputed deletion, to determine whether it changed the primary estimate.
    legacy_rows = [dict(row) for row in disputed_kept]
    for row in legacy_rows:
        row.pop("lag", None)
        row.pop("next_kind", None)
    attach_same_label_lags(legacy_rows)
    legacy_baselines = defaultdict(list)
    for row in legacy_rows:
        if row["n"] >= 3 and row["kind"] in ("ordinary", "abstain") and row.get("lag"):
            legacy_baselines[(row["window"], row["role"])].append(row["lag"])
    legacy_pairs = []
    for hit in (row for row in legacy_rows if row["kind"] == "hit" and row.get("lag")):
        baseline = legacy_baselines.get((hit["window"], hit["role"]), [])
        if baseline:
            legacy_pairs.append({
                "row": hit, "baseline_s": median(baseline),
                "ratio": hit["lag"] / median(baseline),
            })
    current_pair_map = {
        (pair["row"]["window"], pair["row"]["role"], pair["row"]["start"]): pair
        for pair in hit_pairs
    }
    legacy_ratio_deltas = []
    legacy_hit_lag_deltas = []
    for pair in legacy_pairs:
        row = pair["row"]
        key = (row["window"], row["role"], row["start"])
        current = current_pair_map.get(key)
        if current:
            legacy_ratio_deltas.append(abs(pair["ratio"] - current["ratio"]))
            legacy_hit_lag_deltas.append(abs(row["lag"] - current["row"]["lag"]))
    current_short_keys = {
        (p["row"]["window"], p["row"]["role"], p["row"]["start"])
        for p in hit_pairs if p["row"]["lag"] < .6
    }
    legacy_short_keys = {
        (p["row"]["window"], p["row"]["role"], p["row"]["start"])
        for p in legacy_pairs if p["row"]["lag"] < .6
    }

    report = {
        "source_sha256": S01_SHA256,
        "scope": "S01 seven W01 development dates; annotations and local labels only",
        "row_funnel": {
            "raw_development_date_rows": len(raw),
            "after_package_cross_tag_shape_dedup": len(rows),
            "disputed_extra_rows_removed": len(disputed_removed),
            "after_disputed_extra_cross_window_dedup": len(rows) - len(disputed_removed),
            "frozen_plan_expected_total_codas": PLAN_EXPECTED_TOTAL_CODAS,
            "total_count_differences_vs_frozen_plan": {
                "raw_seven_date_rows": len(raw) - PLAN_EXPECTED_TOTAL_CODAS,
                "after_package_cross_tag_filter": len(rows) - PLAN_EXPECTED_TOTAL_CODAS,
                "after_both_shape_filters_sensitivity_only": len(rows) - len(disputed_removed) - PLAN_EXPECTED_TOTAL_CODAS,
            },
            "rows_below_3_clicks_after_package_filter": below_three_package,
            "rows_at_least_3_clicks_after_package_filter": at_least_three_package,
            "same_label_followup_after_package_filter": same_label_followup_package,
            "same_label_followup_count_minus_plan_if_read_as_linked_codas": same_label_followup_package["with_next_same_label_row"] - PLAN_EXPECTED_TOTAL_CODAS,
            "positive_same_label_interval_count_minus_plan_if_read_as_linked_codas": same_label_followup_package["with_positive_same_label_interval"] - PLAN_EXPECTED_TOTAL_CODAS,
            "disputed_rows_removed_by_click_count": dict(sorted(removed_click_counts.items(), key=lambda item: int(item[0]))),
            "rows_below_3_clicks_after_disputed_filter": below_three_disputed,
            "rows_at_least_3_clicks_after_disputed_filter": at_least_three_disputed,
            "same_label_followup_after_disputed_filter": same_label_followup_disputed,
            "same_label_followup_count_after_disputed_minus_plan_if_read_as_linked_codas": same_label_followup_disputed["with_next_same_label_row"] - PLAN_EXPECTED_TOTAL_CODAS,
            "positive_same_label_interval_count_after_disputed_minus_plan_if_read_as_linked_codas": same_label_followup_disputed["with_positive_same_label_interval"] - PLAN_EXPECTED_TOTAL_CODAS,
            "row_kinds": kinds,
        },
        "w01_replay": {
            "eligible_calls": sum(kinds.values()) - kinds["ordinary"],
            "triggered_calls": w01_triggered,
            "hits": kinds["hit"],
            "misses_with_3_plus_remaining": kinds["miss3"],
            "abstentions": kinds["abstain"],
            "expected_hit_over_triggered": "71/74",
        },
        "disputed_cross_window_matches": {
            "count": len(disputed_matches),
            "absolute_time_overlaps": sum(x["absolute_intervals_overlap"] for x in disputed_matches),
            "non_overlapping": sum(not x["absolute_intervals_overlap"] for x in disputed_matches),
            "examples": disputed_matches,
        },
        "effect_of_disputed_deletion_on_primary_s01_estimate": {
            "rows_removed": len(disputed_removed),
            "rows_removed_that_are_w01_hits_or_misses": sum(row["kind"] in ("hit", "miss3") for row in disputed_removed),
            "scored_hit_pairs_with_deletion": len(legacy_pairs),
            "scored_hit_pairs_without_deletion": len(hit_pairs),
            "median_ratio_with_deletion": median([p["ratio"] for p in legacy_pairs]),
            "median_ratio_without_deletion": median([p["ratio"] for p in hit_pairs]),
            "baseline_ratio_pairs_changed": sum(delta > 1e-12 for delta in legacy_ratio_deltas),
            "maximum_absolute_pair_ratio_change": max(legacy_ratio_deltas, default=0.0),
            "hit_lags_changed": sum(delta > 1e-12 for delta in legacy_hit_lag_deltas),
            "short_hit_case_set_unchanged": legacy_short_keys == current_short_keys,
        },
        "same_label_lag_audit": {
            "positive_hit_pairs": len(hit_pairs),
            "hit_rows_censored_or_nonpositive": censored_hits,
            "hit_rows_without_non_hit_baseline": no_baseline_hits,
            "nonpositive_same_label_transitions": len(anomalies),
            "median_hit_lag_s": median([p["row"]["lag"] for p in hit_pairs]),
            "median_hit_to_role_baseline_ratio": median([p["ratio"] for p in hit_pairs]),
            "individual_hit_pairs_above_baseline": sum(p["ratio"] > 1 for p in hit_pairs),
            "individual_hit_pair_n": len(hit_pairs),
            "role_window_units": len(all_units),
            "role_window_median_ratio": median(all_units),
            "role_window_units_above_one": sum(v > 1 for v in all_units),
            "role_window_units_n": len(all_units),
            "cluster_bootstrap_95pct_ci": cluster_bootstrap(units_by_date),
            "by_date": by_date,
            "leave_one_date_out": leave_one_date_out,
            "length_matched": {
                "n": len(length_matched),
                "median_ratio": median(length_matched),
                "ratios_above_one": sum(v > 1 for v in length_matched),
            },
            "short_lags": short_lags,
            "short_hit_cases_lt_0_6_s": [
                {"window": p["row"]["window"], "role": p["row"]["role"],
                 "start_s": p["row"]["start"], "clicks": p["row"]["n"],
                 "lag_s": p["row"]["lag"]}
                for p in hit_pairs if p["row"]["lag"] < .6
            ],
            "next_coda_type_disjoint_counts": transitions,
        },
        "claim_limit": (
            "A positive interval is an inter-annotation interval between local labels. "
            "It is not proof of an animal's silence, identity, hearing, response, or meaning."
        ),
    }

    assert len(raw) == 3030, "Unexpected raw S01 development-date row count"
    assert len(rows) == 2759, "Unexpected W01 cross-tag de-duplicated row count"
    assert len(raw) - PLAN_EXPECTED_TOTAL_CODAS == 649
    assert len(rows) - PLAN_EXPECTED_TOTAL_CODAS == 378
    assert len(rows) - len(disputed_removed) - PLAN_EXPECTED_TOTAL_CODAS == 367
    assert len(disputed_matches) == 11, "Unexpected disputed shape-match count"
    assert len(disputed_removed) == 11, "Unexpected disputed row-removal count"
    assert below_three_package == 12 and at_least_three_package == 2747
    assert below_three_disputed == 10 and at_least_three_disputed == 2738
    assert same_label_followup_package == {
        "at_least_3_clicks": 2747,
        "with_next_same_label_row": 2474,
        "with_positive_same_label_interval": 2473,
        "with_nonpositive_followup_interval": 1,
        "without_same_label_followup": 273,
    }
    assert same_label_followup_disputed == {
        "at_least_3_clicks": 2738,
        "with_next_same_label_row": 2465,
        "with_positive_same_label_interval": 2464,
        "with_nonpositive_followup_interval": 1,
        "without_same_label_followup": 273,
    }
    # Alternative reading only: the frozen plan says total codas, not linked rows.
    assert same_label_followup_package["with_next_same_label_row"] - PLAN_EXPECTED_TOTAL_CODAS == 93
    assert dict(removed_click_counts) == {"1": 2, "3": 3, "4": 2, "5": 4}
    assert sum(x["absolute_intervals_overlap"] for x in disputed_matches) == 0
    assert report["effect_of_disputed_deletion_on_primary_s01_estimate"]["scored_hit_pairs_with_deletion"] == 62
    assert report["effect_of_disputed_deletion_on_primary_s01_estimate"]["baseline_ratio_pairs_changed"] == 1
    assert report["effect_of_disputed_deletion_on_primary_s01_estimate"]["hit_lags_changed"] == 0
    assert report["effect_of_disputed_deletion_on_primary_s01_estimate"]["short_hit_case_set_unchanged"] is True
    assert report["w01_replay"]["triggered_calls"] == 74
    assert report["w01_replay"]["hits"] == 71
    assert len(hit_pairs) == 62
    assert len(non_hit_lags) == 2406
    assert short_lags["0.6"] == {"hit": 3, "hit_n": 62, "non_hit": 8, "non_hit_n": 2406}

    text = json.dumps(report, indent=2)
    print(text)
    if args.json:
        args.json.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
