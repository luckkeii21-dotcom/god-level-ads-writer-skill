#!/usr/bin/env python3
"""
slop_check.py - the batch sameness gate for ad copy.

WHY THIS EXISTS
---------------
On 14 Aug 2026 we shipped 45 ChiropracticWorks captions. Every single caption
passed the compliance gate and scored 33-35/35 on the caption scorecard. The
client rejected the entire batch in one line: "too AI generated with too much
text."

Both existing gates were PER-CAPTION. Nothing ever looked ACROSS the batch.
Measured after the fact:

    45/45 captions opened with the exact string "Collinsville, IL:"
    45/45 contained "4.9 stars across 151 Google reviews"
    45/45 contained "Click Learn more"
    8 separate sentences appeared verbatim 15+ times
    45 captions collapsed into 3 structural moulds
    mean length 196 words, the long variants averaged 331

No human reads one ad. A client reviews twenty in a row, and a prospect sees
the same brand four times in a week. Sameness across the set IS the AI tell,
and it is invisible to every per-item check. This script is the missing check.

USAGE
-----
    python slop_check.py copy.json                # list of strings or objects
    python slop_check.py part1.json part2.json    # several files, one batch
    python slop_check.py drafts/                  # a folder of .txt / .md
    python slop_check.py copy.json --key text     # force the field to read
    python slop_check.py copy.json --quiet        # exit code only

Exit 0 = ship. Exit 1 = rewrite. Nothing ships on a FAIL.

THRESHOLDS
----------
Length bands are measured from the 149-ad chiropractic winners corpus
(Swipe File - Chiro Image Ad Winners/ads.json), median days each ad ran:

    under 60w   n=13   176 days
    60-119w     n=37   211 days   <- best. holds the 2,500-day winner
    120-199w    n=37   102 days
    200-399w    n=42    51 days   <- the death band
    400w+       n=20   100 days

Burstiness = stdev(sentence lengths) / mean(sentence lengths). Published
bands: human prose 0.60-1.20, LLM output 0.15-0.40. The gate sits at 0.50
because ad copy is deliberately clipped and runs lower than essay prose.
"""
import argparse
import json
import os
import re
import statistics as st
import sys
from collections import Counter
from itertools import combinations

DEATH_BAND = (200, 399)
TARGET_BAND = (60, 119)

T = {
    "opener_share": 0.25,
    "closer_share": 0.25,
    "pair_max": 0.45,
    "pair_mean": 0.25,
    "sent_share": 0.20,
    "shape_min": 4,      # distinct paragraph-count shapes, floor
    "shape_top1": 0.40,  # biggest single shape as a share of the batch
    "shape_top3": 0.85,  # top three shapes combined
    "median_words": 160,
    "len_cv": 0.25,
    "death_share": 0.25,
    "burst_mean": 0.50,
    "burst_low_share": 0.40,
    "para_words": 45,
}

AI_PHRASES = [
    "in today's world", "in the digital age", "at the end of the day",
    "it's important to note", "it's worth noting", "that being said",
    "in conclusion", "delve", "tapestry", "seamless", "robust",
    "cutting-edge", "game-changer", "game-changing", "revolutionary",
    "unlock your", "elevate your", "take it to the next level",
    "look no further", "the truth is,", "here's the thing",
    "let me be clear", "in plain terms", "what this means is",
    "furthermore", "moreover", "navigate the", "empower",
    "holistic approach", "transformative", "embark", "harness",
    "underscore", "testament to", "world-class",
]
CONTRAST = [
    r"\bit'?s not\b[^.]{0,40}\bit'?s\b",
    r"\bnot just\b",
    r"\bisn'?t just\b",
    r"\bnot only\b[^.]{0,40}\bbut\b",
    r"\brather than\b",
    r"\binstead of\b",
]
HEDGES = ["it could be argued", "one might say", "in some ways",
          "to some extent", "arguably", "perhaps it is"]

WORD = re.compile(r"[a-z0-9']+")
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿✅✔⭐️]")


def norm(t):
    return WORD.findall(EMOJI.sub(" ", t.lower()))


def sentences(t):
    out = []
    for line in EMOJI.sub(" ", t).split("\n"):
        line = line.strip()
        if not line:
            continue
        out += [s.strip() for s in re.split(r"(?<=[.!?])\s+", line) if s.strip()]
    return [s for s in out if len(s.split()) >= 2]


def paragraphs(t):
    return [p.strip() for p in t.split("\n") if p.strip()]


def burstiness(t):
    lens = [len(s.split()) for s in sentences(t)]
    if len(lens) < 3:
        return None
    m = st.mean(lens)
    return st.pstdev(lens) / m if m else None


def ngrams(tokens, n=3):
    return {tuple(tokens[i:i + n]) for i in range(len(tokens) - n + 1)}


def jaccard(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


TEXT_KEYS = ("text", "primary_text", "primarytext", "pt", "copy", "body",
             "caption", "script", "content")


def harvest(obj, out):
    if isinstance(obj, str):
        if len(obj.split()) >= 12:
            out.append(obj)
    elif isinstance(obj, list):
        for x in obj:
            harvest(x, out)
    elif isinstance(obj, dict):
        hit = False
        for k in TEXT_KEYS:
            v = obj.get(k)
            if isinstance(v, str) and len(v.split()) >= 12:
                out.append(v)
                hit = True
        if not hit:
            for v in obj.values():
                harvest(v, out)


def load(paths, key=None):
    texts = []
    for p in paths:
        if os.path.isdir(p):
            for fn in sorted(os.listdir(p)):
                if fn.lower().endswith((".txt", ".md")):
                    texts.append(open(os.path.join(p, fn), encoding="utf-8").read())
            continue
        if p.lower().endswith(".json"):
            data = json.load(open(p, encoding="utf-8"))
            if key:
                got = []

                def walk(o):
                    if isinstance(o, dict):
                        if isinstance(o.get(key), str):
                            got.append(o[key])
                        for v in o.values():
                            walk(v)
                    elif isinstance(o, list):
                        for v in o:
                            walk(v)

                walk(data)
                texts += got
            else:
                harvest(data, texts)
        else:
            texts.append(open(p, encoding="utf-8").read())
    return texts


class Report:
    def __init__(self):
        self.rows = []

    def add(self, ok, name, detail, hard=True):
        self.rows.append((ok, name, detail, hard))

    @property
    def failed(self):
        return [r for r in self.rows if not r[0] and r[3]]

    @property
    def warned(self):
        return [r for r in self.rows if not r[0] and not r[3]]


def run(texts):
    n = len(texts)
    r = Report()
    toks = [norm(t) for t in texts]
    grams = [ngrams(x) for x in toks]
    words = [len(x) for x in toks]

    # A. batch sameness
    open4 = Counter(" ".join(x[:4]) for x in toks)
    top_o, cnt_o = open4.most_common(1)[0]
    r.add(cnt_o / n <= T["opener_share"], "Opening variety",
          "%d/%d (%.0f%%) share the opener \"%s\" (limit %.0f%%)"
          % (cnt_o, n, cnt_o / n * 100, top_o, T["opener_share"] * 100))

    close5 = Counter(" ".join(x[-5:]) for x in toks)
    top_c, cnt_c = close5.most_common(1)[0]
    r.add(cnt_c / n <= T["closer_share"], "Closing variety",
          "%d/%d (%.0f%%) end on \"%s\" (limit %.0f%%)"
          % (cnt_c, n, cnt_c / n * 100, top_c, T["closer_share"] * 100))

    if n > 1:
        pairs = sorted(((jaccard(grams[i], grams[j]), i, j)
                        for i, j in combinations(range(n), 2)), reverse=True)
        mx, mi, mj = pairs[0]
        mean_p = st.mean(p[0] for p in pairs)
        r.add(mx <= T["pair_max"], "Pairwise overlap (worst pair)",
              "#%d vs #%d share %.0f%% of their 3-word phrases (limit %.0f%%)"
              % (mi + 1, mj + 1, mx * 100, T["pair_max"] * 100))
        r.add(mean_p <= T["pair_mean"], "Pairwise overlap (batch mean)",
              "the average pair shares %.0f%% (limit %.0f%%)"
              % (mean_p * 100, T["pair_mean"] * 100))

    sc = Counter()
    for t in texts:
        for s in set(sentences(t)):
            if len(s.split()) >= 6:
                sc[s] += 1
    worst = sorted(((v, k) for k, v in sc.items() if v / n > T["sent_share"]),
                   reverse=True)
    r.add(not worst, "Recycled sentences",
          ("%d sentence(s) exceed the %.0f%% reuse limit, worst repeats %dx: \"%s...\""
           % (len(worst), T["sent_share"] * 100, worst[0][0], worst[0][1][:52]))
          if worst else "no sentence over the reuse limit")

    # Structural variety. NOT a distinct-shape count: the rejected V1 batch had
    # 8 distinct shapes and the accepted V2 rewrite had 7, so raw count does not
    # discriminate at all. What separates them is the DISTRIBUTION. V1 was
    # {4:14, 10:13, 19:13}, three sharp spikes with gaps between them, which is
    # a three-mould grid. V2 was {1:2, 2:8, 3:16, 4:10, 5:5, 6:3, 9:1}, smooth
    # and contiguous. So gate on concentration, not variety of labels.
    shapes = Counter(len(paragraphs(t)) for t in texts)
    ranked = shapes.most_common()
    biggest = ranked[0][1] / n
    top3 = sum(v for _, v in ranked[:3]) / n
    ok_shape = (len(shapes) >= T["shape_min"]
                and biggest <= T["shape_top1"]
                and top3 <= T["shape_top3"])
    r.add(ok_shape, "Structural variety",
          "%d shapes, biggest is %.0f%% of the batch, top 3 are %.0f%% "
          "(limits: %d shapes, %.0f%%, %.0f%%)"
          % (len(shapes), biggest * 100, top3 * 100, T["shape_min"],
             T["shape_top1"] * 100, T["shape_top3"] * 100))

    # B. length
    med = st.median(words)
    r.add(med <= T["median_words"], "Median length",
          "%.0f words (limit %d, best-surviving band %d-%d)"
          % (med, T["median_words"], TARGET_BAND[0], TARGET_BAND[1]))

    mean_w = st.mean(words)
    cv = st.pstdev(words) / mean_w if mean_w else 0
    r.add(cv >= T["len_cv"], "Length spread",
          "coefficient of variation %.2f (need >= %.2f, low means every piece is the same size)"
          % (cv, T["len_cv"]))

    death = sum(1 for w in words if DEATH_BAND[0] <= w <= DEATH_BAND[1])
    r.add(death / n <= T["death_share"], "Death-band share",
          "%d/%d (%.0f%%) land in %d-%d words, the shortest-lived band in the corpus (limit %.0f%%)"
          % (death, n, death / n * 100, DEATH_BAND[0], DEATH_BAND[1],
             T["death_share"] * 100))

    # C. rhythm
    bs = [b for b in (burstiness(t) for t in texts) if b is not None]
    bm = st.mean(bs) if bs else 0
    if bs:
        lowc = sum(1 for b in bs if b < 0.45)
        r.add(bm >= T["burst_mean"], "Sentence rhythm (burstiness)",
              "mean %.2f (need >= %.2f, LLM band 0.15-0.40, human prose 0.60-1.20)"
              % (bm, T["burst_mean"]))
        r.add(lowc / len(bs) <= T["burst_low_share"], "Flat-rhythm pieces",
              "%d/%d under 0.45 (limit %.0f%%)"
              % (lowc, len(bs), T["burst_low_share"] * 100))

    pw = [st.mean([len(p.split()) for p in paragraphs(t)])
          for t in texts if paragraphs(t)]
    if pw:
        r.add(st.mean(pw) <= T["para_words"], "Paragraph weight",
              "%.0f words per paragraph on average (limit %d, above that it reads as a wall)"
              % (st.mean(pw), T["para_words"]), hard=False)

    # D. lexicon
    joined = "\n".join(texts)
    low = joined.lower()

    em = joined.count("—")
    r.add(em == 0, "Em dashes", "%d found (house style: zero)" % em)

    hits = sorted({p for p in AI_PHRASES if p in low})
    r.add(not hits, "AI phrase list",
          ("%d found: %s" % (len(hits), ", ".join(hits[:6]))) if hits else "clean")

    cn = sum(len(re.findall(p, low)) for p in CONTRAST)
    r.add(cn == 0, "Contrast negation",
          "%d instance(s) of the \"not X, but Y\" move" % cn, hard=False)

    hd = sorted({h for h in HEDGES if h in low})
    r.add(not hd, "Hedging",
          ("%d found: %s" % (len(hd), ", ".join(hd))) if hd else "clean")

    # E. human signal
    fp = sum(1 for t in texts
             if re.search(r"\b(i|i'm|i've|my|we|we're|our)\b", t.lower()))
    r.add(fp > 0, "First-person voice",
          "%d/%d pieces speak as a person. The 2,500-day corpus winner opens \"I'm Dr. Kucma\""
          % (fp, n), hard=False)

    return r, dict(n=n, median=med, mean=mean_w, cv=cv, burst=bm,
                   shapes=len(shapes))


def main():
    ap = argparse.ArgumentParser(description="Batch sameness gate for ad copy.")
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--key", help="force which JSON field holds the copy")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    texts = load(a.paths, a.key)
    if len(texts) < 2:
        print("Need at least 2 pieces of copy to check a batch.")
        return 1

    rep, stats = run(texts)

    if not a.quiet:
        print()
        print("  SLOP CHECK   %d pieces   median %.0fw   mean %.0fw   spread %.2f   rhythm %.2f"
              % (stats["n"], stats["median"], stats["mean"], stats["cv"], stats["burst"]))
        print("  " + "-" * 76)
        for ok, name, detail, hard in rep.rows:
            mark = "PASS" if ok else ("FAIL" if hard else "WARN")
            print("  %s  %-30s %s" % (mark, name, detail))
        print("  " + "-" * 76)

    if rep.failed:
        if not a.quiet:
            print("  REWRITE. %d hard failure(s)." % len(rep.failed))
            print("  Sameness across a batch is the first thing a client sees.")
            print()
        return 1
    if not a.quiet:
        w = ", %d warning(s)" % len(rep.warned) if rep.warned else ""
        print("  SHIP%s." % w)
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
