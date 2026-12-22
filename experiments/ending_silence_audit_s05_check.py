#!/usr/bin/env python3
"""Second, separately written count check for the S05 ending-silence audit."""
import argparse
import csv
import hashlib
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from statistics import median

EXPECTED_SHA256 = "a5be2fc8c5f35efd3b5f815de7c9fcd4791e1e1e1e7eda8c116e399372f1e5b7"


def gate(intervals):
    opening = intervals[:8]
    if len(opening) != 8:
        return False
    if min(opening) < .015 - 1e-8 or max(opening[:2]) > .23 + 1e-7:
        return False
    pivot = 1 if opening[1] > opening[0] else 0
    pace = median(opening[pivot + 1:pivot + 7] if opening[pivot] >= .1 - 1e-10 else opening[:6])
    return .030 <= pace <= .060


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("s05", type=Path)
    args = parser.parse_args()
    digest = hashlib.sha256(args.s05.read_bytes()).hexdigest()
    assert digest == EXPECTED_SHA256, digest

    rows = []
    with args.s05.open(encoding="utf-8-sig", newline="") as stream:
        for record in csv.DictReader(stream):
            intervals = []
            for index in range(1, 40):
                ns = round(Decimal(record["ICI" + str(index)]) * 10**9)
                intervals.append(ns / 10**9)
            while intervals and intervals[-1] == 0:
                intervals.pop()
            trigger = next((i for i in range(7, len(intervals)) if intervals[i] >= .100), None)
            passes = gate(intervals)
            if not passes:
                kind = "ordinary"
            elif trigger is None:
                kind = "abstain"
            elif len(intervals) - trigger - 1 <= 2:
                kind = "hit"
            else:
                kind = "miss3"
            rows.append({
                "window": record["Recording"],
                "role": record["SegmentWhale"],
                "start": float(record["TfS"]),
                "end": float(record["TfS"]) + sum(intervals),
                "clicks": len(intervals) + 1,
                "intervals": intervals,
                "kind": kind,
                "internal_zero": any(value == 0 for value in intervals[:-1]),
            })

    streams = defaultdict(list)
    for row in rows:
        if row["role"]:
            streams[(row["window"], row["role"])].append(row)

    anomalies = 0
    for sequence in streams.values():
        sequence.sort(key=lambda r: r["start"])
        for earlier, later in zip(sequence, sequence[1:]):
            lag = later["start"] - earlier["end"]
            earlier["lag"] = lag if lag > 0 else None
            earlier["next_kind"] = later["kind"]
            anomalies += lag <= 0

    controls = defaultdict(list)
    for row in rows:
        if row["clicks"] >= 3 and row["kind"] in ("ordinary", "abstain") and row.get("lag"):
            controls[(row["window"], row["role"])].append(row["lag"])

    pairs = []
    censored = no_control = 0
    for row in rows:
        if row["kind"] != "hit":
            continue
        if not row.get("lag"):
            censored += 1
        elif not controls[(row["window"], row["role"])]:
            no_control += 1
        else:
            pairs.append(row["lag"] / median(controls[(row["window"], row["role"])]))

    nonhit = [
        row["lag"] for row in rows
        if row["clicks"] >= 3 and row["kind"] in ("ordinary", "abstain") and row.get("lag")
    ]

    matched_ratios = []
    for hit in rows:
        if hit["kind"] != "hit" or not hit.get("lag"):
            continue
        pool = [
            row for row in rows
            if row["window"] == hit["window"] and row["role"] == hit["role"]
            and row["clicks"] >= 3 and row["kind"] in ("ordinary", "abstain")
            and row.get("lag")
        ]
        near = [row for row in pool if abs(row["clicks"] - hit["clicks"]) <= 2]
        if not near and pool:
            nearest = min(abs(row["clicks"] - hit["clicks"]) for row in pool)
            near = [row for row in pool if abs(row["clicks"] - hit["clicks"]) == nearest]
        if near:
            matched_ratios.append(hit["lag"] / median([row["lag"] for row in near]))

    short = {}
    for threshold in (.3, .6, 1.0):
        short[str(threshold)] = [
            sum(row["lag"] < threshold for row in rows
                if row["kind"] == "hit" and row.get("lag") is not None),
            sum(row["kind"] == "hit" and row.get("lag") is not None for row in rows),
            sum(value < threshold for value in nonhit),
            len(nonhit),
        ]

    transitions = {"hit_prev": [0, 0], "nonhit_prev": [0, 0]}
    for row in rows:
        if "next_kind" not in row:
            continue
        bucket = transitions["hit_prev" if row["kind"] == "hit" else "nonhit_prev"]
        bucket[1] += 1
        bucket[0] += row["next_kind"] == "hit"

    kinds = defaultdict(int)
    for row in rows:
        kinds[row["kind"]] += 1

    role_units = defaultdict(list)
    for row, ratio in zip(
        (row for row in rows if row["kind"] == "hit" and row.get("lag") and controls[(row["window"], row["role"])]),
        pairs
    ):
        role_units[(row["window"], row["role"])].append(ratio)
    unit_medians = [median(values) for values in role_units.values()]

    result = {
        "rows": len(rows),
        "segments": len({row["window"] for row in rows}),
        "label_windows": len({(row["window"], row["role"]) for row in rows}),
        "missing_labels": sum(not row["role"] for row in rows),
        "internal_zero_rows": sum(row["internal_zero"] for row in rows),
        "kinds": dict(kinds),
        "triggered": kinds["hit"] + kinds["miss3"],
        "scored_hit_pairs": len(pairs),
        "censored_hits": censored,
        "hit_rows_without_control": no_control,
        "positive_nonhit_intervals": len(nonhit),
        "median_hit_baseline_ratio": median(pairs),
        "role_window_units": len(unit_medians),
        "role_window_median_ratio": median(unit_medians),
        "length_matched": [len(matched_ratios), median(matched_ratios)],
        "short_lags": short,
        "next_coda_type": transitions,
        "nonpositive_transitions": anomalies,
    }

    assert result["rows"] == 5731, result
    assert result["segments"] == 17, result
    assert result["label_windows"] == 103, result
    assert result["missing_labels"] == 0, result
    assert result["internal_zero_rows"] == 3, result
    assert result["triggered"] == 84, result
    assert result["kinds"]["hit"] == 79, result
    assert result["kinds"]["miss3"] == 5, result
    assert result["kinds"]["abstain"] == 12, result
    assert result["scored_hit_pairs"] == 77, result
    assert result["censored_hits"] == 2, result
    assert result["hit_rows_without_control"] == 0, result
    assert result["positive_nonhit_intervals"] == 5546, result
    assert abs(result["median_hit_baseline_ratio"] - 1.0188632249398353) < 1e-12, result
    assert result["role_window_units"] == 16, result
    assert abs(result["role_window_median_ratio"] - 1.22953895981444) < 1e-12, result
    assert result["length_matched"][0] == 77, result
    assert abs(result["length_matched"][1] - 1.913569997137066) < 1e-12, result
    assert result["short_lags"]["0.3"] == [8, 77, 516, 5546], result
    assert result["short_lags"]["0.6"] == [15, 77, 939, 5546], result
    assert result["short_lags"]["1.0"] == [29, 77, 1492, 5546], result
    assert result["next_coda_type"]["hit_prev"] == [11, 77], result
    assert result["next_coda_type"]["nonhit_prev"] == [66, 5551], result
    assert result["nonpositive_transitions"] == 0, result

    print("Independent S05 check: PASS")
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
