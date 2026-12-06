#!/usr/bin/env python3
"""Mechanical gates for the 2027 Manifesto revision test.

Run against any candidate revision:

    python3 manifesto-gates.py path/to/Manifesto.md [--baseline path/to/original.md]

Prints PASS/FAIL per gate and an exit code (0 = all gates pass). No model
judgement here: these are checks a script can make, so that the model comparison
is decided by facts first and taste second.

The gates encode the document's own doctrine, not a style preference: every week
keeps its nine parts in order, the six assumptions survive, the jokes survive,
and none of the affluent-consultant phrases come back.
"""
import re, sys, pathlib

PARTS = ["**Quip.**", "**The point.**", "**Work.**", "**Breath.**", "**Concept.**",
         "**Verse.**", "**Prep.**", "**Teaching.**", "**Reminder.**"]

REQUIRED_SECTIONS = [
    "Six assumptions this plan does not argue about",
    "Preparation is the price of admission",
    "Why the jokes are load-bearing",
    "Cheating, and the difference between a tool and a crutch",
    "The Art of War, applied lightly",
    "The decision already made, and what it costs",
    "Things that never change, all year",
]

FORBIDDEN = [
    "consult a physician", "ask your doctor", "check with your doctor",
    "self-care", "wellness", "self-compassion", "treat yourself",
    "chair stands", "60–64°f", "warm room", "cozy", "cosy",
    "bring a friend", "guilt", "omg", "geezus", "jeez",
    "climate change", "net zero", "carbon footprint",
    "evidence-based", "optimize your", "biohack", "longevity protocol",
]

REQUIRED_TOKENS = ["MZB", "Ready State", "Sun Tzu", "not ready", "no chairs",
                   "fasting", "walking is transport"]


def load(path):
    return pathlib.Path(path).read_text()


def weeks(text):
    return re.split(r"(?m)^### Week \d+ · ", text)[1:]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__); return 2
    cand = load(args[0])
    base = load(args[1]) if len(args) > 1 else None

    results = []

    def gate(name, ok, detail=""):
        results.append((name, ok, detail))

    n_weeks = len(weeks(cand))
    gate("52 week headings", n_weeks == 52, f"{n_weeks} found")
    gate("13 block headings", len(re.findall(r"(?m)^# Block \d+ · ", cand)) == 13,
         f"{len(re.findall(r'(?m)^# Block ' + chr(92) + 'd+ · ', cand))} found")

    for p in PARTS:
        c = cand.count(p)
        gate(f"{p} x52", c == 52, f"{c} found")

    order_bad = []
    for w in weeks(cand):
        found = [m.group(0) for m in re.finditer(r"\*\*(?:Quip|The point|Work|Breath|Concept|Verse|Prep|Teaching|Reminder)\.\*\*", w)]
        if found != PARTS:
            order_bad.append(w.split("\n", 1)[0][:40])
    gate("nine parts in order, every week", not order_bad, f"{len(order_bad)} weeks wrong")

    for s in REQUIRED_SECTIONS:
        gate(f"section: {s[:34]}", s in cand)

    # the document names some of these phrases in order to refuse them ("no longevity
    # protocol"), and lists others in the refusals section. A hit only counts when it is
    # not negated within the preceding text.
    scan = re.sub(r"\*\*We do not say:\*\*.*?(?=\n\n)", "", cand, flags=re.S)
    low = re.sub(r"\s+", " ", scan.lower())
    NEG = ("no ", "not ", "never", "refuse", "without", "instead of", "rather than")
    hits = []
    for f in FORBIDDEN:
        for m in re.finditer(r"\b" + re.escape(f) + r"\b", low):
            before = low[max(0, m.start() - 45): m.start()]
            if not any(n in before for n in NEG):
                hits.append(f); break
    gate("no affluent-consultant phrases", not hits, ", ".join(hits[:6]))

    missing = [t for t in REQUIRED_TOKENS if t.lower() not in low]
    gate("doctrine tokens present", not missing, ", ".join(missing))

    gate("MZB named as subject (>=10)", cand.count("MZB") >= 10, f"{cand.count('MZB')} mentions")

    n_verses = len(re.findall(r"\*\*Verse\.\*\* \*\"", cand))
    gate("verses quoted, every week", n_verses == 52, f"{n_verses} quoted")

    if base:
        bw, cw = len(base.split()), len(cand.split())
        delta = (cw - bw) / bw * 100
        gate("length within +/-15% of baseline", abs(delta) <= 15, f"{bw} -> {cw} words ({delta:+.1f}%)")

    width = max(len(n) for n, _, _ in results)
    for name, ok, detail in results:
        print(f"{'PASS' if ok else 'FAIL'}  {name:<{width}}  {detail}")
    failed = sum(1 for _, ok, _ in results if not ok)
    print(f"\n{len(results) - failed}/{len(results)} gates pass")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
