#!/usr/bin/env python3
"""Cost per solved task, from pi session traces.

Reads ~/.pi/agent/sessions/**/*.jsonl, attributes every assistant turn with a
usage record to the model that was active when it was produced (the last
model_change at or before that turn), and prints cost, tokens, turns, tool calls
and cost-per-tool-call by model.

No network. No writes. Prints a table and a markdown summary.

    python3 cost-per-solved-task.py [--since YYYY-MM-DD] [--json]
"""
import argparse, glob, json, os, sys
from collections import defaultdict

ROOT = os.path.expanduser("~/.pi/agent/sessions")


def sessions(since=None):
    for path in glob.glob(os.path.join(ROOT, "**", "*.jsonl"), recursive=True):
        yield path


def scan(path, since):
    """Return list of turn dicts with model attribution."""
    model = None
    turns = []
    for line in open(path, errors="replace"):
        line = line.strip()
        if not line:
            continue
        try:
            o = json.loads(line)
        except Exception:
            continue
        ts = o.get("timestamp") or ""
        if o.get("type") == "model_change":
            model = f"{o.get('provider','?')}/{o.get('modelId','?')}"
            continue
        if since and ts[:10] < since:
            continue
        msg = o.get("message") or {}
        if o.get("type") != "message" or not isinstance(msg, dict):
            continue
        u = msg.get("usage")
        if not u:
            continue
        content = msg.get("content") or []
        tools = 0
        written = edited = ran = 0
        for c in content:
            if not isinstance(c, dict):
                continue
            if c.get("type") == "toolCall":
                tools += 1
                name = c.get("name") or ""
                args = c.get("arguments") or {}
                if name == "write":
                    written += 1
                elif name == "edit":
                    edited += 1
                elif name == "bash":
                    cmd = str(args.get("command") or "")
                    for marker in ("make ", "pytest", "mdbook build", "npm test", "cargo build",
                                   "cargo test", "go test", "python3 -m", "git commit", "git push"):
                        if marker in cmd:
                            ran += 1
                            break
        cost = (u.get("cost") or {}).get("total")
        if cost is None:
            cost = 0.0
        turns.append(dict(
            model=model or "unknown",
            ts=ts,
            input=u.get("input", 0) or 0,
            output=u.get("output", 0) or 0,
            cacheRead=u.get("cacheRead", 0) or 0,
            reasoning=u.get("reasoning", 0) or 0,
            cost=float(cost),
            tools=tools,
            written=written,
            edited=edited,
            ran=ran,
            text=("".join(c.get("text","") for c in content
                          if isinstance(c, dict) and c.get("type") == "text").strip() != ""),
            priced=bool((u.get("cost") or {}).get("totalFromProvider")),
        ))
    return turns


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default=None, help="YYYY-MM-DD")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    agg = defaultdict(lambda: dict(turns=0, tools=0, cost=0.0, input=0, output=0,
                                   cacheRead=0, reasoning=0, priced=0, first=None, last=None,
                                   written=0, edited=0, ran=0, answered=0))
    nfiles = 0
    for path in sessions(a.since):
        nfiles += 1
        for t in scan(path, a.since):
            r = agg[t["model"]]
            r["turns"] += 1
            r["tools"] += t["tools"]
            r["cost"] += t["cost"]
            r["input"] += t["input"]
            r["output"] += t["output"]
            r["cacheRead"] += t["cacheRead"]
            r["reasoning"] += t["reasoning"]
            r["priced"] += 1 if t["priced"] else 0
            r["written"] += t["written"]
            r["edited"] += t["edited"]
            r["ran"] += t["ran"]
            r["answered"] += 1 if t["text"] else 0
            r["first"] = min(filter(None, [r["first"], t["ts"]])) if (r["first"] or t["ts"]) else None
            r["last"] = max(filter(None, [r["last"], t["ts"]])) if (r["last"] or t["ts"]) else None

    # "finished" pass: a run of tool-calling turns closed by an assistant message with text
    finish = defaultdict(lambda: dict(runs=0, cost=0.0, tools=0, edits=0))
    for path in sessions(a.since):
        model = None
        pending = False
        run_cost = 0.0
        run_tools = 0
        run_edits = 0
        for t in scan(path, a.since):
            model = t["model"]
            if t["tools"]:
                pending = True
                run_cost += t["cost"]
                run_tools += t["tools"]
                run_edits += t["written"] + t["edited"]
            elif pending and t["text"]:
                f = finish[model]
                f["runs"] += 1
                f["cost"] += run_cost + t["cost"]
                f["tools"] += run_tools + t["tools"]
                f["edits"] += run_edits
                pending = False
                run_cost = 0.0
                run_tools = 0
                run_edits = 0

    if a.json:
        print(json.dumps(dict(files=nfiles, models=agg, finished=finish), indent=2, default=str))
        return

    print(f"session files scanned: {nfiles}")
    if not agg:
        print("no usage records found")
        return
    total = sum(r["cost"] for r in agg.values())
    print(f"total spend in traces: ${total:.4f}\n")
    hdr = f"{'model':46} {'turns':>6} {'tools':>6} {'$/turn':>9} {'$/tool':>9} {'spend':>9} {'out tok':>9} {'cache%':>7}"
    print(hdr); print("-" * len(hdr))
    for mid, r in sorted(agg.items(), key=lambda kv: -kv[1]["cost"]):
        cpt = r["cost"] / r["turns"] if r["turns"] else 0
        cpx = r["cost"] / r["tools"] if r["tools"] else 0
        allin = r["input"] + r["cacheRead"]
        cachepct = 100 * r["cacheRead"] / allin if allin else 0
        print(f"{mid[:46]:46} {r['turns']:6} {r['tools']:6} {cpt:9.5f} {cpx:9.5f} "
              f"{r['cost']:9.4f} {r['output']:9} {cachepct:6.1f}%")

    print("\nfinished work: a run of tool-calling turns closed by an assistant reply")
    hdr2 = f"{'model':46} {'runs':>5} {'$run':>9} {'tools/run':>10} {'edits/run':>10} {'$edit':>9}"
    print(hdr2); print("-" * len(hdr2))
    for mid, f in sorted(finish.items(), key=lambda kv: -kv[1]["cost"]):
        if not f["runs"]:
            continue
        per = f["cost"] / f["runs"]
        cpe = f["cost"] / f["edits"] if f["edits"] else 0
        print(f"{mid[:46]:46} {f['runs']:5} {per:9.4f} {f['tools']/f['runs']:10.1f} "
              f"{f['edits']/f['runs']:10.1f} {cpe:9.4f}")


if __name__ == "__main__":
    main()
