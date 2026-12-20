"""Independent verification of the decisive T03 numbers.

Second implementation: does not import ending_silence.py. Reimplements the
W01 opening/trigger rules from the prose in discoveries/closing.md and
recomputes the reported medians and counts straight from the CSV rows.
"""
import csv
import sys
from collections import defaultdict

EXPECT = {
    "S01": dict(hits=62, above=19, ratio=.86, lag=2.776, lt03=0, lt06=3,
                next_hit=40, next_total=65),
    "S05": dict(hits=77, above=40, ratio=1.02, lag=1.559, lt03=8, lt06=15,
                next_hit=11, next_total=77),
}
DEV_TAGS = {"sw106a", "sw106b", "sw114a", "sw114b", "sw119a", "sw119b",
            "sw061b", "sw078a", "sw078b", "sw078c", "sw085a", "sw090a", "sw090b"}


def median(x):
    s = sorted(x)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def opening_ok(q):
    """Prose rule from closing.md: 8 gaps, each >=15 ms, first two <=230 ms;
    the opening median is over the six gaps after the larger of the first
    two when that one is >=100 ms, else over the first six; keep 30-60 ms."""
    if len(q) < 8 or min(q) < .015 or max(q[:2]) > .23:
        return False
    k = 1 if q[1] > q[0] else 0
    six = q[k + 1:k + 7] if q[k] >= .1 else q[:6]
    return .030 <= median(six) <= .060


def kind_of(gaps):
    """Return hit / miss3 / abstain / ordinary per the W01 rule."""
    if not opening_ok(gaps[:8]):
        return "ordinary"
    k = next((j + 1 for j in range(7, len(gaps)) if gaps[j] >= .100), None)
    if k is None:
        return "abstain"
    return "hit" if len(gaps) - k <= 2 else "miss3"


def parse_s01(path):
    rows = []
    with open(path, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            tag = row["REC"][:6]
            if tag in DEV_TAGS:
                n = int(row["nClicks"])
                gaps = [float(row[f"ICI{i}"]) for i in range(1, n)]
                rows.append((row["REC"], row["Whale"], tag, float(row["TsTo"]), gaps))
    return rows


def parse_s05(path):
    rows = []
    with open(path, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            gaps = [float(row[f"ICI{i}"] or 0) for i in range(1, 40)]
            while gaps and gaps[-1] == 0:
                gaps.pop()
            rows.append((row["Recording"], row["SegmentWhale"], "birth",
                         float(row["TfS"]), gaps))
    return rows


DAY = {"sw106a": "2014-04-16", "sw106b": "2014-04-16",
       "sw114a": "2014-04-24", "sw114b": "2014-04-24",
       "sw119a": "2014-04-29", "sw119b": "2014-04-29",
       "sw061b": "2015-03-02",
       "sw078a": "2015-03-19", "sw078b": "2015-03-19", "sw078c": "2015-03-19",
       "sw085a": "2015-03-26",
       "sw090a": "2015-03-31", "sw090b": "2015-03-31"}


def dedup_s01(rows):
    """Two dedup rules from closing.py and the repo date rules:
    (a) same day, same length, gaps within 2 ms on different tags -> one view;
    (b) same tag, same length, gaps within 2 ms in different windows -> one view."""
    seen_day, seen_tag = defaultdict(list), defaultdict(list)
    keep = []
    for rec, whale, tag, ts, gaps in rows:
        dup = False
        for other, g in seen_day[DAY[tag], len(gaps)]:
            if other != tag and max((abs(a - b) for a, b in zip(gaps, g)), default=0) < .002:
                dup = True
                break
        if not dup:
            for w, g in seen_tag[tag, len(gaps)]:
                if w != rec and max((abs(a - b) for a, b in zip(gaps, g)), default=0) < .002:
                    dup = True
                    break
        if dup:
            continue
        seen_day[DAY[tag], len(gaps)].append((tag, gaps))
        seen_tag[tag, len(gaps)].append((rec, gaps))
        keep.append((rec, whale, tag, ts, gaps))
    return keep


def verify(src, rows):
    exp = EXPECT[src]
    wins = defaultdict(list)
    for rec, whale, tag, ts, gaps in rows:
        wins[rec].append((whale, ts, gaps))
    hit_lags, ratios = [], []
    above = short03 = short06 = 0
    next_kind, base_kind = defaultdict(int), defaultdict(int)
    for rec, group in wins.items():
        by_role = defaultdict(list)
        for whale, ts, gaps in group:
            by_role[whale].append((ts, gaps))
        for role, stream in by_role.items():
            stream.sort()
            kinds = [kind_of(g) for _, g in stream]
            for i, (ts, gaps) in enumerate(stream):
                # base rate: what kind follows any same-role coda
                if i + 1 < len(stream):
                    base_kind[kinds[i + 1]] += 1
                if kinds[i] != "hit" or i + 1 >= len(stream):
                    continue
                lag = stream[i + 1][0] - (ts + sum(gaps))
                if lag <= 0:
                    continue
                # next-coda kind counts every hit with a same-role follow-up
                next_kind[kinds[i + 1]] += 1
                # pre-registered rule: scored pairs need a same-role
                # non-trigger baseline in the same window
                base = [stream[j + 1][0] - (stream[j][0] + sum(stream[j][1]))
                        for j in range(len(stream) - 1)
                        if kinds[j] in ("abstain", "ordinary")
                        and len(stream[j][1]) >= 2]
                if not base:
                    continue
                hit_lags.append(lag)
                short03 += lag < .3
                short06 += lag < .6
                b = median(base)
                ratios.append(lag / b)
                above += lag > b
    results = dict(hits=len(hit_lags), above=above,
                   ratio=median(ratios) if ratios else None,
                   lag=median(hit_lags) if hit_lags else None,
                   lt03=short03, lt06=short06,
                   next_hit=next_kind.get("hit", 0),
                   next_total=sum(next_kind.values()))
    ok = True
    for key, want in exp.items():
        got = results[key]
        good = (abs(got - want) <= .005) if isinstance(want, float) else got == want
        ok &= good
        print(f"  {src} {key}: got {got}, want {want} -> {'OK' if good else 'FAIL'}")
    print(f"  {src} next-kind full: {dict(next_kind)}")
    print(f"  {src} base-kind full: {dict(base_kind)}")
    return ok


def main(s01_path, s05_path):
    ok = verify("S01", dedup_s01(parse_s01(s01_path)))
    ok &= verify("S05", parse_s05(s05_path))
    print("VERIFICATION:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
