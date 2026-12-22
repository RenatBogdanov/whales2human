#!/usr/bin/env python3
"""Second, separately written count check for the S01 T03 audit."""
import argparse
import csv
import hashlib
from collections import defaultdict
from pathlib import Path
from statistics import median

EXPECTED_HASH = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
DATE = {
    "sw106a":"2014-04-16", "sw106b":"2014-04-16",
    "sw114a":"2014-04-24", "sw114b":"2014-04-24",
    "sw119a":"2014-04-29", "sw119b":"2014-04-29",
    "sw061b":"2015-03-02",
    "sw078a":"2015-03-19", "sw078b":"2015-03-19", "sw078c":"2015-03-19",
    "sw085a":"2015-03-26",
    "sw090a":"2015-03-31", "sw090b":"2015-03-31",
}


def eligible(gaps):
    first = gaps[:8]
    if len(first) != 8:
        return False
    if min(first) < .015 - 1e-8 or max(first[:2]) > .23 + 1e-7:
        return False
    pivot = 1 if first[1] > first[0] else 0
    pace = median(first[pivot + 1:pivot + 7] if first[pivot] >= .1 - 1e-10 else first[:6])
    return .03 <= pace <= .06


def same_label_followup_funnel(rows):
    """Independently count rows with a same-REC, same-label successor."""
    groups = defaultdict(list)
    for row in rows:
        groups[(row["rec"], row["role"])].append(row)
    eligible = [row for row in rows if row["clicks"] >= 3]
    with_followup = 0
    positive = 0
    for stream in groups.values():
        stream.sort(key=lambda row: row["start"])
        for left, right in zip(stream, stream[1:]):
            if left["clicks"] < 3:
                continue
            with_followup += 1
            if right["start"] - left["end"] > 0:
                positive += 1
    return {
        "at_least_3_clicks": len(eligible),
        "with_next_same_label_row": with_followup,
        "with_positive_same_label_interval": positive,
        "with_nonpositive_followup_interval": with_followup - positive,
        "without_same_label_followup": len(eligible) - with_followup,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("s01", type=Path)
    args = ap.parse_args()
    digest = hashlib.sha256(args.s01.read_bytes()).hexdigest()
    assert digest == EXPECTED_HASH, digest

    rows = []
    with args.s01.open(encoding="utf-8-sig", newline="") as handle:
        for record in csv.DictReader(handle):
            tag = record["REC"][:6]
            if tag not in DATE or not record["Whale"]:
                continue
            clicks = int(record["nClicks"])
            intervals = [float(record["ICI" + str(k)]) for k in range(1, clicks)]
            start = float(record["TsTo"])
            trigger = next((k for k in range(7, len(intervals)) if intervals[k] >= .1), None)
            passes = eligible(intervals)
            kind = "ordinary"
            if passes:
                if trigger is None:
                    kind = "abstain"
                elif len(intervals) - trigger - 1 <= 2:
                    kind = "hit"
                else:
                    kind = "miss3"
            rows.append({
                "rec": record["REC"], "tag": tag, "day": DATE[tag],
                "role": record["Whale"], "clicks": clicks, "gaps": intervals,
                "start": start, "end": start + sum(intervals), "kind": kind,
            })

    # Rebuild the package's first, same-day cross-tag de-duplication.
    groups = defaultdict(list)
    unique = []
    for row in rows:
        key = (row["day"], len(row["gaps"]))
        duplicate = False
        for prior in groups[key]:
            if prior["tag"] == row["tag"]:
                continue
            if all(abs(a - b) < .002 for a, b in zip(row["gaps"], prior["gaps"])):
                duplicate = True
                break
        if not duplicate:
            groups[key].append(row)
            unique.append(row)

    # Count disputed shape matches separately from the rows removed by its rule.
    groups = defaultdict(list)
    shape_matches = []
    for row in unique:
        key = (row["tag"], len(row["gaps"]))
        for prior in groups[key]:
            if prior["rec"] != row["rec"] and all(
                abs(a - b) < .002 for a, b in zip(row["gaps"], prior["gaps"])
            ):
                overlap = max(row["start"], prior["start"]) < min(row["end"], prior["end"])
                shape_matches.append(overlap)
        groups[key].append(row)

    # Recompute the same-tag cross-window deletion count.
    seen = defaultdict(list)
    after_disputed = []
    disputed_removed = []
    for row in unique:
        key = (row["tag"], len(row["gaps"]))
        duplicate = any(
            old_rec != row["rec"]
            and all(abs(a - b) < .002 for a, b in zip(row["gaps"], old_gaps))
            for old_rec, old_gaps in seen[key]
        )
        if not duplicate:
            seen[key].append((row["rec"], row["gaps"]))
            after_disputed.append(row)
        else:
            disputed_removed.append(row)

    removed_clicks = defaultdict(int)
    for row in disputed_removed:
        removed_clicks[str(row["clicks"])] += 1

    same_label_followup_package = same_label_followup_funnel(unique)
    same_label_followup_disputed = same_label_followup_funnel(after_disputed)

    streams = defaultdict(list)
    for row in unique:
        streams[(row["rec"], row["role"])].append(row)
    for values in streams.values():
        values.sort(key=lambda r: r["start"])
        for left, right in zip(values, values[1:]):
            gap = right["start"] - left["end"]
            left["lag"] = gap if gap > 0 else None
            left["next_kind"] = right["kind"]

    baselines = defaultdict(list)
    for row in unique:
        if row["clicks"] >= 3 and row["kind"] in ("ordinary", "abstain") and row.get("lag"):
            baselines[(row["rec"], row["role"])].append(row["lag"])

    paired = []
    censored = 0
    missing_baseline = 0
    for row in unique:
        if row["kind"] != "hit":
            continue
        if not row.get("lag"):
            censored += 1
        elif not baselines[(row["rec"], row["role"])]:
            missing_baseline += 1
        else:
            paired.append(row)

    controls = [
        row for row in unique
        if row["clicks"] >= 3 and row["kind"] in ("ordinary", "abstain") and row.get("lag")
    ]
    hit_short = sum(row["lag"] < .6 for row in paired)
    control_short = sum(row["lag"] < .6 for row in controls)
    transition = {"hit_prev": [0, 0], "nonhit_prev": [0, 0]}
    for row in unique:
        if "next_kind" not in row:
            continue
        bucket = transition["hit_prev" if row["kind"] == "hit" else "nonhit_prev"]
        bucket[1] += 1
        bucket[0] += row["next_kind"] == "hit"

    counts = defaultdict(int)
    for row in unique:
        counts[row["kind"]] += 1

    result = {
        "raw_rows": len(rows),
        "after_package_cross_tag_dedup": len(unique),
        "after_disputed_cross_window_dedup": len(after_disputed),
        "extra_rows_removed": len(unique) - len(after_disputed),
        "same_tag_window_shape_matches": len(shape_matches),
        "matching_intervals_with_absolute_time_overlap": sum(shape_matches),
        "rows_below_3_clicks_after_package_filter": sum(row["clicks"] < 3 for row in unique),
        "rows_at_least_3_clicks_after_package_filter": sum(row["clicks"] >= 3 for row in unique),
        "disputed_rows_removed_by_click_count": dict(sorted(removed_clicks.items(), key=lambda item: int(item[0]))),
        "disputed_rows_removed_that_are_triggered": sum(row["kind"] in ("hit", "miss3") for row in disputed_removed),
        "rows_below_3_clicks_after_disputed_filter": sum(row["clicks"] < 3 for row in after_disputed),
        "rows_at_least_3_clicks_after_disputed_filter": sum(row["clicks"] >= 3 for row in after_disputed),
        "frozen_plan_expected_total_codas": 2381,
        "total_count_differences_vs_frozen_plan": {
            "raw_seven_date_rows": len(rows) - 2381,
            "after_package_cross_tag_filter": len(unique) - 2381,
            "after_both_shape_filters_sensitivity_only": len(after_disputed) - 2381,
        },
        "same_label_followup_after_package_filter": same_label_followup_package,
        "same_label_followup_count_minus_plan_if_read_as_linked_codas": same_label_followup_package["with_next_same_label_row"] - 2381,
        "same_label_followup_after_disputed_filter": same_label_followup_disputed,
        "same_label_followup_count_after_disputed_minus_plan_if_read_as_linked_codas": same_label_followup_disputed["with_next_same_label_row"] - 2381,
        "kind_counts": dict(counts),
        "w01_triggered": counts["hit"] + counts["miss3"],
        "hit_rows_paired": len(paired),
        "censored_hit_rows": censored,
        "hit_rows_without_baseline": missing_baseline,
        "positive_nonhit_lags": len(controls),
        "short_lags": [hit_short, len(paired), control_short, len(controls)],
        "next_coda_type": transition,
    }

    assert result["raw_rows"] == 3030, result
    assert result["after_package_cross_tag_dedup"] == 2759, result
    assert result["extra_rows_removed"] == 11, result
    assert result["same_tag_window_shape_matches"] == 11, result
    assert result["matching_intervals_with_absolute_time_overlap"] == 0, result
    assert result["rows_below_3_clicks_after_package_filter"] == 12, result
    assert result["rows_at_least_3_clicks_after_package_filter"] == 2747, result
    assert result["disputed_rows_removed_by_click_count"] == {"1": 2, "3": 3, "4": 2, "5": 4}, result
    assert result["disputed_rows_removed_that_are_triggered"] == 0, result
    assert result["rows_below_3_clicks_after_disputed_filter"] == 10, result
    assert result["rows_at_least_3_clicks_after_disputed_filter"] == 2738, result
    assert result["same_label_followup_after_package_filter"] == {
        "at_least_3_clicks": 2747,
        "with_next_same_label_row": 2474,
        "with_positive_same_label_interval": 2473,
        "with_nonpositive_followup_interval": 1,
        "without_same_label_followup": 273,
    }, result
    assert result["same_label_followup_after_disputed_filter"] == {
        "at_least_3_clicks": 2738,
        "with_next_same_label_row": 2465,
        "with_positive_same_label_interval": 2464,
        "with_nonpositive_followup_interval": 1,
        "without_same_label_followup": 273,
    }, result
    assert result["total_count_differences_vs_frozen_plan"] == {
        "raw_seven_date_rows": 649,
        "after_package_cross_tag_filter": 378,
        "after_both_shape_filters_sensitivity_only": 367,
    }, result
    # Alternative reading only: 2,381 is a plan total, not a linked-row target.
    assert result["same_label_followup_count_minus_plan_if_read_as_linked_codas"] == 93, result
    assert result["same_label_followup_count_after_disputed_minus_plan_if_read_as_linked_codas"] == 84, result
    assert result["kind_counts"]["hit"] == 71, result
    assert result["w01_triggered"] == 74, result
    assert result["hit_rows_paired"] == 62, result
    assert result["censored_hit_rows"] == 6, result
    assert result["hit_rows_without_baseline"] == 3, result
    assert result["positive_nonhit_lags"] == 2406, result
    assert result["short_lags"] == [3, 62, 8, 2406], result
    assert result["next_coda_type"]["hit_prev"] == [40, 65], result
    assert result["next_coda_type"]["nonhit_prev"] == [26, 2419], result

    print("Independent S01 check: PASS")
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
