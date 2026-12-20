"""T03. Does the same role pause after a forecast ending?

Replays the W01 trigger definition from closing.py, then measures the
interval from a coda's last click to the same role's next annotated
coda inside the same recording window. Compares trigger-hit codas with
the same role's non-trigger codas in the same window.

Usage: python3 -I ending_silence.py S01.csv S05.csv [--check] [--dump out.json]
All times in seconds. No third-party packages.
"""
import argparse
import csv
import hashlib
import io
import json
import math
import random
import re
import sys
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from statistics import median

sys.path.insert(0, str(Path(__file__).resolve().parent))
from closing import DATES, HASHES, calls, opening, score  # exact W01 logic


def verify_hash(path, key):
    if hashlib.sha256(Path(path).read_bytes()).hexdigest() != HASHES[key]:
        raise ValueError(f"{Path(path).name} differs from the release in SOURCES.md")


def replay_w01(s01, s05):
    """Reproduce the published W01 counts before any silence is measured."""
    import contextlib
    print("W01 replay check (must match discoveries/closing.md before continuing)")
    for key, path, expect in (("dominica", s01, "71/74"), ("birth", s05, "79/84")):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            score(key, path)
        text = buf.getvalue()
        ok = expect in text
        print(f"  {key}: {'OK' if ok else 'MISMATCH'} ({expect} expected)")
        if not ok:
            print(text)
            raise SystemExit("W01 replay failed; silence numbers would not be trustworthy")


def load_s01(path):
    """All development-date codas with role and start time, deduplicated
    across same-day tag views with the W01 rule (gaps within 2 ms)."""
    codas = []
    with open(path, encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            tag = row["REC"][:6]
            if tag not in DATES:
                continue  # spent dates cannot serve another test
            n = int(row["nClicks"])
            if n < 1 or not row["Whale"]:
                continue
            gaps = [float(row[f"ICI{i}"]) for i in range(1, n)]
            codas.append(dict(window=row["REC"], role=row["Whale"], tag=tag,
                              day=DATES[tag], start=float(row["TsTo"]), gaps=gaps))
    # W01 dedup: same day, same length, different tag, gaps within 2 ms
    seen = defaultdict(list)
    kept = []
    for c in codas:
        previous = seen[c["day"], len(c["gaps"])]
        if any(c["tag"] != other and len(c["gaps"]) == len(old) and
               max((abs(a - b) for a, b in zip(c["gaps"], old)), default=0) < .002
               for other, old in previous):
            continue
        previous.append((c["tag"], c["gaps"]))
        kept.append(c)
    return kept


def load_s05(path):
    """Birth-encounter codas, parsed exactly like closing.py (internal zeros kept)."""
    codas = []
    with open(path, encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            gaps = [round(Decimal(row[f"ICI{i}"]) * 10**9) / 10**9 for i in range(1, 40)]
            while gaps and gaps[-1] == 0:
                gaps.pop()
            codas.append(dict(window=row["Recording"], role=row["SegmentWhale"], tag="birth",
                              day="2023-07-08", start=float(row["TfS"]),
                              gaps=[float(g) for g in gaps]))
    return codas


def classify(codas):
    """Label each coda with the W01 roles and compute its post-lag."""
    for c in codas:
        g = c["gaps"]
        c["nclicks"] = len(g) + 1
        c["last"] = c["start"] + sum(g)
        c["elig"] = opening(g) is not None
        k = next((i + 1 for i in range(7, len(g)) if g[i] >= .100), None)
        c["trigger"] = k is not None
        c["remaining"] = None if k is None else len(g) - k
        if c["elig"] and c["trigger"]:
            c["kind"] = "hit" if c["remaining"] <= 2 else "miss3"
        elif c["elig"]:
            c["kind"] = "abstain"
        else:
            c["kind"] = "ordinary"
    return codas


def measure_lags(codas):
    """Same-role next-coda lag inside each window. Cross-window is censored."""
    windows = defaultdict(list)
    for c in codas:
        windows[c["window"]].append(c)
    anomalies = 0
    for w, group in windows.items():
        by_role = defaultdict(list)
        for c in group:
            by_role[c["role"]].append(c)
        for role, stream in by_role.items():
            stream.sort(key=lambda c: c["start"])
            for c, nxt in zip(stream, stream[1:]):
                lag = nxt["start"] - c["last"]
                if lag <= 0:
                    anomalies += 1
                    c["lag"] = None
                    c["anomaly"] = True
                else:
                    c["lag"] = lag
            stream[-1]["lag"] = None  # censored: no same-role follow-up in window
    return codas, anomalies


def pooled_stats(lags):
    if not lags:
        return dict(n=0)
    s = sorted(lags)
    q = lambda p: s[min(len(s) - 1, int(p * len(s)))]
    return dict(n=len(s), median=median(s), q1=q(.25), q3=q(.75),
                max=s[-1], share_gt_05=sum(x > .5 for x in s) / len(s),
                share_gt_1=sum(x > 1 for x in s) / len(s),
                share_gt_2=sum(x > 2 for x in s) / len(s),
                share_lt_03=sum(x < .3 for x in s) / len(s))


def sign_test(wins):
    """Exact two-sided binomial test against a fair coin."""
    n = len(wins)
    k = sum(wins)
    if n == 0:
        return k, n, 1.0
    tail = sum(math.comb(n, i) for i in range(0, min(k, n - k) + 1))
    return k, n, min(1.0, 2 * tail / 2**n)


def bootstrap_ci(values, stat=median, rounds=10000, seed=7):
    if len(values) < 5:
        return None
    rng = random.Random(seed)
    out = []
    for _ in range(rounds):
        sample = [values[rng.randrange(len(values))] for _ in values]
        out.append(stat(sample))
    out.sort()
    return out[249], out[9749]


def analyze(name, codas):
    """All pre-registered comparisons for one source."""
    hits = [c for c in codas if c["kind"] == "hit"]
    by_wr = defaultdict(list)
    for c in codas:
        if c["nclicks"] >= 3 and c["kind"] in ("abstain", "ordinary") and c["lag"]:
            by_wr[(c["window"], c["role"])].append(c["lag"])
    pairs, no_baseline, censored_hits = [], 0, 0
    for h in hits:
        base = by_wr.get((h["window"], h["role"]), [])
        if h["lag"] is None:
            censored_hits += 1
            continue
        if not base:
            no_baseline += 1
            continue
        b = median(base)
        pairs.append(dict(hit=h, base=b, ratio=h["lag"] / b, delta=h["lag"] - b,
                          n_base=len(base)))
    # length-matched control: same-role non-trigger codas within +-2 clicks
    len_pairs, len_no = [], 0
    for h in hits:
        if h["lag"] is None:
            continue
        pool = [c for c in codas if c["window"] == h["window"] and c["role"] == h["role"]
                and c["nclicks"] >= 3 and c["kind"] in ("abstain", "ordinary") and c["lag"]]
        near = [c for c in pool if abs(c["nclicks"] - h["nclicks"]) <= 2]
        if not near and pool:  # nearest in length as the plan allows
            d = min(abs(c["nclicks"] - h["nclicks"]) for c in pool)
            near = [c for c in pool if abs(c["nclicks"] - h["nclicks"]) == d]
        if not near:
            len_no += 1
            continue
        b = median([c["lag"] for c in near])
        len_pairs.append(dict(hit=h, base=b, ratio=h["lag"] / b,
                              n_base=len(near), matched_nclicks=median([c["nclicks"] for c in near])))
    # role-window medians (the independence unit)
    wr = defaultdict(list)
    for p in pairs:
        wr[(p["hit"]["window"], p["hit"]["role"])].append(p["ratio"])
    wr_ratios = [median(v) for v in wr.values()]
    # date breakdown: hit lags vs the matched role baselines used that day
    by_day = defaultdict(lambda: dict(hit_lags=[], base_lags=[]))
    for p in pairs:
        d = p["hit"]["day"]
        by_day[d]["hit_lags"].append(p["hit"]["lag"])
        by_day[d]["base_lags"].append(p["base"])
    hit_pooled = [p["hit"]["lag"] for p in pairs]
    ordinary_lags = [c["lag"] for c in codas
                     if c["nclicks"] >= 3 and c["kind"] in ("abstain", "ordinary") and c["lag"]]
    ratios = [p["ratio"] for p in pairs]
    k, n, pval = sign_test([r > 1 for r in ratios])
    kw, nw, pw = sign_test([r > 1 for r in wr_ratios])
    ci = bootstrap_ci(ratios)
    result = dict(
        name=name,
        n_codas=len(codas),
        n_windows=len({c["window"] for c in codas}),
        n_roles=len({(c["window"], c["role"]) for c in codas}),
        kinds={k: sum(1 for c in codas if c["kind"] == k)
               for k in ("hit", "miss3", "abstain", "ordinary")},
        hits_censored=censored_hits,
        hits_no_baseline=no_baseline,
        hits_scored=len(pairs),
        hit_lags=pooled_stats(hit_pooled),
        ordinary_lags=pooled_stats(ordinary_lags),
        median_ratio=median(ratios) if ratios else None,
        median_delta=median([p["delta"] for p in pairs]) if pairs else None,
        share_above_base=k / n if n else None,
        sign_k=k, sign_n=n, sign_p=pval,
        role_windows=dict(n=len(wr_ratios),
                          median_ratio=median(wr_ratios) if wr_ratios else None,
                          sign_k=kw, sign_n=nw, sign_p=pw),
        ratio_ci=ci,
        len_matched=dict(scored=len(len_pairs), no_baseline=len_no,
                         median_ratio=median([p["ratio"] for p in len_pairs]) if len_pairs else None,
                         share_above_base=None),
        by_day={d: dict(hit_median=median(v["hit_lags"]),
                        hit_n=len(v["hit_lags"]),
                        base_median=median(v["base_lags"]))
                for d, v in sorted(by_day.items())},
    )
    lp = [p["ratio"] for p in len_pairs]
    result["len_matched"]["share_above_base"] = (sum(r > 1 for r in lp) / len(lp)) if lp else None
    if lp:
        lk, ln, lpv = sign_test([r > 1 for r in lp])
        result["len_matched"].update(sign_k=lk, sign_n=ln, sign_p=lpv)
        lwr = defaultdict(list)
        for p in len_pairs:
            lwr[(p["hit"]["window"], p["hit"]["role"])].append(p["ratio"])
        lwr_ratios = [median(v) for v in lwr.values()]
        lwk, lwn, lwpv = sign_test([r > 1 for r in lwr_ratios])
        result["len_matched"].update(role_windows=len(lwr_ratios),
                                     role_median_ratio=median(lwr_ratios),
                                     role_sign_k=lwk, role_sign_n=lwn, role_sign_p=lwpv)
    # descriptive: post-lag after the 3+ contradiction cases
    result["miss3_lags"] = [(c["window"], c["role"], round(c["lag"], 3), c["remaining"])
                            for c in codas if c["kind"] == "miss3" and c["lag"]]
    result["miss3_censored"] = sum(1 for c in codas if c["kind"] == "miss3" and c["lag"] is None)
    # short-lag shares: the annotation-cut signature (cf. PR #107 merge window)
    short = dict()
    for thr in (.3, .6, 1.0):
        h, hn = sum(1 for x in hit_pooled if x < thr), len(hit_pooled)
        o, on = sum(1 for x in ordinary_lags if x < thr), len(ordinary_lags)
        short[f"hit_lt_{thr}"], short["hit_n"] = h, hn
        short[f"ord_lt_{thr}"], short["ord_n"] = o, on
        short[f"fisher_p_{thr}"] = fisher_exact(h, hn - h, o, on - o)
    result["short_lags"] = short
    # candidate boundary cases: scored hits whose next same-role coda starts < 0.6 s
    result["hit_short_cases"] = [(p["hit"]["window"], p["hit"]["role"],
                                 round(p["hit"]["lag"], 3), p["hit"]["nclicks"])
                                for p in pairs if p["hit"]["lag"] < .6]
    # same-role rows that overlap (annotation anomaly)
    result["anomalies"] = [(c["window"], c["role"], round(c["start"], 3), c["nclicks"])
                           for c in codas if c.get("anomaly")]
    # S05 rows with internal zeros (ambiguous, kept visible)
    result["internal_zeros"] = sum(1 for c in codas
                                   if any(g == 0 for g in c["gaps"][:-1]))
    return result, pairs, len_pairs


def print_result(r):
    print(f"\n=== {r['name']} ===")
    print(f"codas {r['n_codas']} in {r['n_windows']} windows, {r['n_roles']} role-windows")
    print(f"kinds: {r['kinds']}")
    print(f"trigger-hit codas: scored {r['hits_scored']}, censored {r['hits_censored']}, "
          f"no baseline {r['hits_no_baseline']}")
    for key, label in (("hit_lags", "post-ending lag, scored hits"),
                       ("ordinary_lags", "post-coda lag, non-trigger codas")):
        s = r[key]
        if s.get("n"):
            print(f"  {label}: n={s['n']} median={s['median']:.3f}s "
                  f"(IQR {s['q1']:.3f}-{s['q3']:.3f}, max {s['max']:.1f}) "
                  f">1s {s['share_gt_1']:.1%}, <0.3s {s['share_lt_03']:.1%}")
        else:
            print(f"  {label}: none")
    if r["hits_scored"]:
        print(f"  paired median ratio {r['median_ratio']:.2f}, "
              f"median delta {r['median_delta']:.3f}s")
        print(f"  hits above their role baseline: {r['sign_k']}/{r['sign_n']}, "
              f"sign test p={r['sign_p']:.4f}")
        ci = r["ratio_ci"]
        if ci:
            print(f"  bootstrap 95% CI of median ratio: {ci[0]:.2f}-{ci[1]:.2f}")
        rw = r["role_windows"]
        print(f"  role-window medians: n={rw['n']}, median ratio {rw['median_ratio']:.2f}, "
              f"above 1: {rw['sign_k']}/{rw['sign_n']}, p={rw['sign_p']:.4f}")
        lm = r["len_matched"]
        if lm["scored"]:
            print(f"  length-matched: scored {lm['scored']}, median ratio {lm['median_ratio']:.2f}, "
                  f"above 1 {lm['share_above_base']:.1%}, sign {lm.get('sign_k')}/{lm.get('sign_n')} "
                  f"p={lm.get('sign_p'):.4f}; role-window medians {lm.get('role_windows')} "
                  f"units, median {lm.get('role_median_ratio'):.2f}, "
                  f"above 1 {lm.get('role_sign_k')}/{lm.get('role_sign_n')} "
                  f"p={lm.get('role_sign_p'):.4f}")
        else:
            print(f"  length-matched: none scored")
        for d, v in r["by_day"].items():
            print(f"  {d}: hits {v['hit_n']}, hit median {v['hit_median']:.3f}s vs "
                  f"base median {v['base_median']:.3f}s")
    if r["miss3_lags"]:
        print(f"  3+ contradiction cases with follow-up (window, role, lag s, remaining): "
              f"{r['miss3_lags']}")
    if r["miss3_censored"]:
        print(f"  3+ contradiction cases censored: {r['miss3_censored']}")
    s = r["short_lags"]
    for thr in (.3, .6, 1.0):
        print(f"  lags < {thr}s: hits {s[f'hit_lt_{thr}']}/{s['hit_n']} "
              f"({s[f'hit_lt_{thr}']/max(1,s['hit_n']):.1%}) vs "
              f"non-trigger {s[f'ord_lt_{thr}']}/{s['ord_n']} "
              f"({s[f'ord_lt_{thr}']/max(1,s['ord_n']):.1%}), "
              f"Fisher p={s[f'fisher_p_{thr}']:.4f}")
    if r["hit_short_cases"]:
        print(f"  hit cases followed within 0.6 s (window, role, lag, clicks): "
              f"{r['hit_short_cases']}")
    if r["anomalies"]:
        print(f"  overlapping same-role rows excluded: {r['anomalies']}")
    print(f"  rows with internal zero gaps: {r['internal_zeros']}")


def self_check(s01_path, s05_path, pairs):
    """Independent recount of decisive cases straight from the CSV rows."""
    rng = random.Random(3)
    sample = rng.sample(pairs, min(5, len(pairs)))
    raw = defaultdict(dict)
    for path, loader in ((s01_path, load_s01), (s05_path, load_s05)):
        for c in loader(path):
            raw[(c["window"], c["role"], round(c["start"], 6))] = c
    bad = 0
    for p in sample:
        h = p["hit"]
        key = (h["window"], h["role"], round(h["start"], 6))
        base = raw[key]
        group = sorted((c for c in raw.values()
                        if c["window"] == h["window"] and c["role"] == h["role"]),
                       key=lambda c: c["start"])
        i = group.index(base)
        lag = group[i + 1]["start"] - (base["start"] + sum(base["gaps"]))
        if abs(lag - h["lag"]) > 1e-9:
            bad += 1
            print(f"  CHECK FAIL {key}: {lag} vs {h['lag']}")
    print(f"self-check: {len(sample) - bad}/{len(sample)} recomputed lags agree"
          + (" - PASS" if not bad else " - FAIL"))
    return not bad


def fisher_exact(a, b, c, d):
    """Two-sided Fisher exact test for [[a, b], [c, d]] without SciPy."""
    from math import lgamma, exp, log
    n, r = a + b + c + d, a + b
    logp = lambda x: lgamma(x + 1)
    def log_prob(k):
        return (logp(r) + logp(n - r) + logp(a + c) + logp(b + d)
                - logp(n) - logp(k) - logp(r - k) - logp(a + c - k) - logp(b + d - r + k))
    lo = max(0, r - (b + d))
    hi = min(r, a + c)
    obs = log_prob(a)
    tot = sum(exp(log_prob(k)) for k in range(lo, hi + 1))
    tail = sum(exp(log_prob(k)) for k in range(lo, hi + 1) if log_prob(k) <= obs + 1e-7)
    return min(1.0, tail / tot)


def extra_guards(name, codas):
    """Post-plan additions (exploratory, rivals 1 and 4): other-role
    immediate starts, candidate cut-case detail, next-coda type."""
    out = dict()
    windows = defaultdict(list)
    for c in codas:
        windows[c["window"]].append(c)
    hits = [c for c in codas if c["kind"] == "hit" and c["lag"]]
    # other-role starts within a short window after the last click
    for thr in (.3, .6):
        h = o = 0
        for c in hits:
            last = c["last"]
            h += any(o != c and abs(o["start"] - last) < thr and o["start"] >= last
                     for o in windows[c["window"]] if o["role"] != c["role"])
        n_ord = h_ord = 0
        for c in codas:
            if c["nclicks"] >= 3 and c["kind"] in ("abstain", "ordinary") and c["lag"]:
                last = c["last"]
                n_ord += 1
                h_ord += any(o["start"] >= last and o["start"] - last < thr
                             for o in windows[c["window"]] if o["role"] != c["role"])
        out[f"other_role_lt_{thr}"] = dict(hits=f"{h}/{len(hits)}", ordinary=f"{h_ord}/{n_ord}",
                                          p_fisher=fisher_exact(h, len(hits) - h, h_ord, n_ord - h_ord))
    # candidate cut cases: hit followed < 0.6 s, show gap shapes
    detail = []
    for c in hits:
        if c["lag"] < .6:
            group = sorted((x for x in windows[c["window"]] if x["role"] == c["role"]),
                           key=lambda x: x["start"])
            i = group.index(c)
            nxt = group[i + 1]
            detail.append(dict(window=c["window"], role=c["role"],
                               hit_clicks=c["nclicks"],
                               hit_last_gaps=[round(g, 3) for g in c["gaps"][-4:]],
                               next_clicks=nxt["nclicks"],
                               next_first_gaps=[round(g, 3) for g in nxt["gaps"][:4]],
                               lag=round(c["lag"], 3)))
    out["cut_candidates"] = detail
    # what kind of coda follows a hit? (bout clustering of slow trains)
    kinds_after = defaultdict(int)
    n_next = 0
    for c in hits:
        group = sorted((x for x in windows[c["window"]] if x["role"] == c["role"]),
                       key=lambda x: x["start"])
        i = group.index(c)
        if i + 1 < len(group):
            kinds_after[group[i + 1]["kind"]] += 1
            n_next += 1
    out["next_coda_kind"] = dict(kinds_after)
    # base rate of hits among codas that follow any coda of the same role
    base_after = defaultdict(int)
    for w, group in windows.items():
        by_role = defaultdict(list)
        for c in group:
            by_role[c["role"]].append(c)
        for role, stream in by_role.items():
            stream.sort(key=lambda x: x["start"])
            for c, nxt in zip(stream, stream[1:]):
                base_after[nxt["kind"]] += 1
    out["next_kind_base"] = dict(base_after)
    k_after_hit = kinds_after.get("hit", 0)
    k_base_hit = base_after.get("hit", 0)
    n_base = sum(base_after.values())
    out["next_kind_fisher"] = dict(
        after_hit=f"{k_after_hit}/{n_next}",
        base=f"{k_base_hit}/{n_base}",
        p=fisher_exact(k_after_hit, n_next - k_after_hit, k_base_hit, n_base - k_base_hit))
    # window overlap audit: real time-interval intersections within one
    # deployment (windows on different deployments/tags use different
    # clocks and cannot overlap). S05 segments are separate clocks: the
    # encounter is sequential but TfS restarts per segment, so cross-segment
    # comparison is meaningless and only same-segment lags are used.
    spans = {}
    for w, group in windows.items():
        spans[w] = (min(c["start"] for c in group), max(c["last"] for c in group),
                    sorted({c["role"] for c in group}), c["tag"])
    overlaps = []
    by_dep = defaultdict(list)
    for w, (a0, a1, ar, tag) in spans.items():
        by_dep[(tag, re.sub(r"_\d+$", "", w))].append((a0, a1, ar, w))
    for dep, items in by_dep.items():
        items.sort()
        for (a0, a1, ar, wa), (b0, b1, br, wb) in zip(items, items[1:]):
            if b0 < a1:  # genuine interval intersection on the same clock
                overlaps.append((wa, wb, round(a1 - b0, 1), sorted(set(ar) & set(br))))
    out["window_overlaps"] = overlaps
    return out


def dedup_cross_window(codas, source):
    """S01 only: same day, same length, same gaps within 2 ms on different
    windows of the same deployment may be one exchange heard twice. Also
    removes within-window duplicate rows the W01 dedup cannot see because
    they sit in different windows. Returns the kept list."""
    if source != "S01":
        return codas
    kept, seen = [], defaultdict(list)
    for c in codas:
        key = (c["tag"], len(c["gaps"]))
        dup = False
        for other, old in seen[key]:
            if other != c["window"] and len(old) == len(c["gaps"]) and \
               max((abs(a - b) for a, b in zip(c["gaps"], old)), default=0) < .002:
                dup = True
                break
        if not dup:
            seen[key].append((c["window"], c["gaps"]))
            kept.append(c)
    return kept


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("s01", type=Path)
    ap.add_argument("s05", type=Path)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--dump", type=Path)
    args = ap.parse_args()
    verify_hash(args.s01, "dominica")
    verify_hash(args.s05, "birth")
    replay_w01(args.s01, args.s05)
    s01 = classify(load_s01(args.s01))
    s05 = classify(load_s05(args.s05))
    n01 = len(s01)
    s01 = dedup_cross_window(s01, "S01")
    print(f"\nS01 cross-window duplicate views removed: {n01 - len(s01)}")
    s01, a1 = measure_lags(s01)
    s05, a2 = measure_lags(s05)
    print(f"\nwithin-role overlaps excluded: S01 {a1}, S05 {a2}")
    results, all_pairs = [], []
    for name, codas in (("S01 development dates", s01), ("S05 birth encounter", s05)):
        r, pairs, _ = analyze(name, codas)
        r["extra"] = extra_guards(name, codas)
        results.append(r)
        all_pairs.extend(pairs)
        print_result(r)
        e = r["extra"]
        for thr in (.3, .6):
            x = e[f"other_role_lt_{thr}"]
            print(f"  other-role start < {thr}s after last click: hits {x['hits']} vs "
                  f"ordinary {x['ordinary']}, Fisher p={x['p_fisher']:.4f}")
        for d in e["cut_candidates"]:
            print(f"  cut candidate {d['window']}/{d['role']}: hit {d['hit_clicks']}clk "
                  f"last gaps {d['hit_last_gaps']} -> lag {d['lag']}s -> next "
                  f"{d['next_clicks']}clk first gaps {d['next_first_gaps']}")
        print(f"  next coda kind after hits: {e['next_coda_kind']} "
              f"(base rate after any same-role coda: {e['next_kind_base']}, "
              f"Fisher p={e['next_kind_fisher']['p']:.2e})")
        if e["window_overlaps"]:
            print(f"  window overlaps with shared roles (w1, w2, seconds, roles): "
                  f"{e['window_overlaps']}")
    if args.check:
        if not self_check(args.s01, args.s05, all_pairs):
            raise SystemExit("self-check failed")
    if args.dump:
        args.dump.write_text(json.dumps(results, indent=1, default=str))
        print(f"\nwrote {args.dump}")


if __name__ == "__main__":
    main()
