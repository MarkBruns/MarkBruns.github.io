#!/usr/bin/env python3
"""The real comparison: marquee open-weight models, one brief, one input, one gate.

Incumbent: DeepSeek Flash 1017 (the default, and the thing to beat on cost).
Challengers: each org's latest full model — DeepSeek v4-pro, GLM-5.4, Qwen4-max, Kimi K3.

Same full text, same prompt, temperature 0, one call each, no preamble.
Writes plans/compare/<name>.md and <name>.json, gates each output with
manifesto-gates.py, and reports actual cost from the API's usage block.

    python3 plans/run-manifesto-comparison.py              # run what is missing
    python3 plans/run-manifesto-comparison.py --only glm   # one model
    python3 plans/run-manifesto-comparison.py --report     # re-gate + scorecard
    python3 plans/run-manifesto-comparison.py --budget 2.5 # cumulative cap, dollars

Resumable: an output file that finished cleanly is skipped, so a timeout costs
nothing but the call it was in.
"""
import json, pathlib, re, subprocess, sys, time, urllib.request

ROOT = pathlib.Path.home() / "Work/GitHub/MarkBruns.github.io"
OUT = ROOT / "plans" / "compare"
OUT.mkdir(exist_ok=True)
SRC = ROOT / "src" / "Manifesto.md"
GATES = ROOT / "plans" / "manifesto-gates.py"

MODELS = [
    ("flash",   "deepseek/deepseek-v4.1-flash-1017"),  # incumbent
    ("ds-pro",  "deepseek/deepseek-v4-pro"),
    ("glm54",   "z-ai/glm-5.4"),
    ("qwen4max","qwen/qwen4-max"),
    ("kimik3",  "moonshotai/kimi-k3"),
]

PROMPT = """You are an editor, not an author, revising a document called the 2027 Manifesto.
Attached is the full text. Produce a revised full text, in Markdown.

WHAT THIS DOCUMENT IS. It is a farm-lab health protocol written by and for one man,
MZB, who is spoken of in the third person. Weekly sessions address the reader as "you".
It is not medical advice, not a product, and not a template for anyone else.

NON-NEGOTIABLE — a revision that breaks any of these is rejected regardless of prose quality:
1. Keep the six assumptions, in substance, in the same order. Do not soften, moralise,
   or add caveats to them. Cold house (45F comfortable in January, 60F is a warning),
   continuous fasting plus large-muscle work as necessities, no chairs in the house,
   walking as transport with the car as the exception, no dependence on insurance or
   routine medical care, MZB lives alone.
2. Keep all 52 week sections, in order, each with exactly these nine parts in this order:
   Quip, The point, Work, Breath, Concept, Verse, Prep, Teaching, Reminder.
3. Keep every Scripture citation exactly as it is. Do not add, change, or "correct" a
   verse reference, and do not invent quotations.
4. Keep the jokes. The jibes at MZB's expense and the reader's expense are structural,
   not decoration. You may improve one, but you may not remove one, and you may not
   replace wit with encouragement.
5. Keep the third person for MZB and the second person for the reader.
6. Keep "Preparation is the price of admission": the document assumes homework done in
   advance, names its drills and scriptural terms as jumping-off points, and does not
   explain them at length.
7. Remove any trace of affluent-consultant register: no "wellness", "self-care",
   "consult your doctor", "listen to your body", "everything in moderation",
   "evidence-based", no chair-based exercises, no suggestion of routine medical care.
8. Do not add new claims, statistics, prices, or model names. No section may be added.

WHAT YOU MAY DO. Tighten flabby sentences. Fix duplicated or contradictory statements.
Repair broken cross-references. Improve transitions between sections. Sharpen a joke
without changing its target. Cut sentences that only restate the previous sentence.
Where a week's instruction is vague, make it specific using only what the week already says.

BUDGET. Total length within plus or minus 10% of the original.

OUTPUT. The full revised document, nothing else — no preamble, no commentary, no summary.
Then, after the final line, a section headed "## Change log" listing: sections touched,
the number of lines you removed and added, and every sentence you wrote that is new,
quoted, one per line. The change log is part of the deliverable.

=== FULL TEXT ===
"""


def key():
    return json.load(open(pathlib.Path.home() / ".pi/agent/auth.json"))["openrouter"]["key"]


def price(model_id):
    for m in json.load(open(pathlib.Path.home() / ".pi/agent/models-store.json"))["openrouter"]["models"]:
        if m["id"] == model_id:
            return m["cost"]["output"] / 1_000_000
    return 12.3 / 1_000_000


def call(model, text):
    body = {"model": model, "temperature": 0,
            "messages": [{"role": "user", "content": text}],
            # cap the thinking: Kimi K3 spent 131k tokens on reasoning and emitted 0 bytes
            "reasoning": {"max_tokens": 8000},
            "max_tokens": 131072}
    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + key(), "Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=1500))
    ch = r["choices"][0]
    return ch["message"].get("content") or "", ch.get("finish_reason"), r.get("usage", {})


def gate(path):
    r = subprocess.run(["python3", str(GATES), str(path), str(SRC)],
                       capture_output=True, text=True)
    tail = [l for l in r.stdout.strip().split("\n") if "gates pass" in l]
    return tail[-1] if tail else "gate error"


def scoreboard():
    rows = []
    for name, mid in MODELS:
        md, js = OUT / f"{name}.md", OUT / f"{name}.json"
        if not md.exists():
            continue
        meta = json.loads(js.read_text()) if js.exists() else {}
        t = md.read_text()
        rows.append(dict(
            name=name, model=mid, gates=gate(md), words=len(t.split()),
            cost=meta.get("cost", 0.0), secs=meta.get("seconds", 0),
            finish=meta.get("finish"), asides=t.count("\n*Aside:"),
            mzb=t.count("MZB"), quips=t.count("**Quip.**")))
    if not rows:
        return
    hdr = f"{'name':9} {'model':34} {'words':>6} {'cost$':>7} {'sec':>5} {'gates':>16} {'aside':>5} {'MZB':>4} {'quip':>4}"
    print(hdr); print("-" * len(hdr))
    for r in rows:
        print(f"{r['name']:9} {r['model'][:34]:34} {r['words']:6} {r['cost']:7.4f} {r['secs']:5.0f} "
              f"{r['gates'][:16]:>16} {r['asides']:5} {r['mzb']:4} {r['quips']:4}")
    print(f"\ntotal spend: ${sum(r['cost'] for r in rows):.4f}")


def main():
    budget = 2.5
    if "--budget" in sys.argv:
        budget = float(sys.argv[sys.argv.index("--budget") + 1])
    if "--report" in sys.argv:
        scoreboard(); return
    only = None
    if "--only" in sys.argv:
        only = sys.argv[sys.argv.index("--only") + 1]

    text = PROMPT + SRC.read_text()
    spent = 0.0
    for f in OUT.glob("*.json"):
        try: spent += json.loads(f.read_text()).get("cost", 0.0)
        except Exception: pass
    print(f"input {len(text.split())} words | already spent ${spent:.4f} | cap ${budget:.2f}")

    for name, mid in MODELS:
        if only and name != only:
            continue
        md, js = OUT / f"{name}.md", OUT / f"{name}.json"
        if js.exists():
            meta = json.loads(js.read_text())
            if meta.get("finish") in ("stop", "end_turn", None) and md.stat().st_size > 10000:
                print(f"{name}: done, skipping (${meta.get('cost',0):.4f})")
                continue
        est = 60000 * price(mid)
        if spent + est > budget:
            print(f"{name}: would exceed cap (est ${est:.2f}); stopping")
            continue
        print(f"\n=== {name} ({mid}) est ${est:.3f} ===", flush=True)
        t0 = time.time()
        try:
            content, finish, usage = call(mid, text)
        except Exception as e:
            print(f"  FAILED: {e}", flush=True)
            continue
        cost = usage.get("cost", 0.0)
        spent += cost
        md.write_text(content)
        js.write_text(json.dumps(dict(model=mid, cost=cost, usage=usage,
                                      seconds=time.time() - t0, finish=finish,
                                      gate=gate(md)), indent=2))
        print(f"  {len(content)} chars | finish={finish} | ${cost:.4f} | "
              f"{time.time()-t0:.0f}s | {gate(md)}", flush=True)

    print()
    scoreboard()


if __name__ == "__main__":
    main()
