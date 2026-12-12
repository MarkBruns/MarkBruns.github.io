# The 2027 Objective: compile the intention, not the model

*A repository for the engineering work of 2027: an intent compiler that turns a stated need into a buildable artifact, a branch-parallel way of exploring the alternatives, and a survey of the holes that stand between the two.*

---

**You can compile a program for every machine on earth. You cannot compile an intention for any of them.**

That asymmetry is the largest untouched piece of engineering left, and 2027 is the year this repository works on it. A man wants a bench that husks hazelnuts while he stands — from the scrap plywood in his shed, in one afternoon, for a hundred and twenty dollars. What he gets today is a free CAD package, six weeks of tutorials, a model he has no way to check, and a drawing nobody can build from. **The software became free. The capability did not.**

The deliverable here is therefore **not a CAD package and not a model**. It is a **build package**: a machine program, a cut list, a procedure with checks, a bill, and an acceptance test.

## Who this is for

| You | What you will find |
|---|---|
| **A man with a shed and a thing he wants made** | the build package, and instructions compiled for your hands |
| **A builder, a shop teacher, an artisan** | procedures with checks that can fail, and a cut list that sums to the design |
| **A compiler or systems engineer** | a physical IR, dialects, progressive lowering, gates as passes |
| **An agent-harness engineer** | multi-agent review patterns, small evaluated judges, and the corpus that makes them honest |

## The three working papers

| Artifact | The claim, in one line | Status |
|---|---|---|
| **[The Intent Compiler](plans/2027-01-intent-compiler-build-ready.md)** | the deliverable is a build package, and a pair of hands is a backend | revision 0 |
| **[Branch-Parallel Geometry](plans/2027-01-branch-parallel-geometry.md)** | a variant is a branch, a branch is a worktree, and a gate table decides instead of a meeting | revision 0 |
| **[The Stitching Paper](plans/2027-01-stitching-paper-dev-and-model-ecosystem.md)** | the centre of gravity has moved from languages to intermediate representations; here are the holes and who is closing them | revision 0 |

The [opening](plans/2027-00-opening.md) is shared by all three: the same hook, the same four bets, the same schedule. The [six-day papers](plans/) beside them are the same method applied to a body instead of a bench — six numbers, once a month, gates and a governor.

## Four bets, and the willingness to lose them

1. The missing layer is **a physical IR**, not a better kernel.
2. **Design theory is executable** — a matrix, a graph, a rule set, a constraint system, an objective — and nobody has typed it.
3. **Judgement belongs to small, narrow, evaluated models.** The generalist is a commodity.
4. **The corpus is the moat** — fifty gated parts, a hundred build packages, a rule pack. Everything else can be bought, copied, or replaced next quarter.

## What would falsify this

Published in advance, because a claim without a falsifier is a mood. Three of the five:

- **The IR is the centre** → a company dominates by owning a *format* instead of an IR, and the strategy becomes licensing rather than architecture.
- **TRIZ and the other traditions are encodable and useful** → forty rules generate variants that the gates always reject.
- **Structured emission is the hinge** → models that write prose plus a checker keep beating models that emit IR.

The full table is §16 of [the stitching paper](plans/2027-01-stitching-paper-dev-and-model-ecosystem.md). **If you have a falsifier, it is worth more to this repository than agreement is.**

## What is in here

| Path | What it is |
|---|---|
| [`plans/`](plans/) | the working papers: intent, geometry, stitching, the six-day training papers, the 52-week agendas |
| [`src/`](src/) + [`book.toml`](book.toml) | the mdBook: `journal/`, `Manifesto.md`, PARA structure |
| [`journal/`](journal/) | one file per date, the raw log |
| [`lyrics/`](lyrics/) | the dub-poetry corpus and the Suno prompts (110 songs, 100 style prompts, 25 Russian wilderness songs) |
| [`formerREADME.md`](formerREADME.md) | the previous front page, kept rather than deleted |
| `book/` | the built site — generated, not edited |

## Start here

1. **Read the opening** — [628 words](plans/2027-00-opening.md). If it does not make you want to argue, stop there.
2. **Stress the method, not the prose** — §15 of the stitching paper is an eight-hour protocol for contradicting the whole thing with evidence: read MLIR's dialects, Halide's algorithm/schedule split, `egg`'s tutorial, then try to encode three of the forty principles.
3. **Bring the hard case** — a shed, a scrap pile, a house, a hedgerow, or a §16 falsifier.

## Status

**Revision 0, 2026-12-12.** The plan is scheduled to be wrong: **revision one lands 18 December, revision two on 25 December, revision three on 31 December** — one per week, each a real revision. On 1 January 2027 the work starts with a fourth version and the first three in the bin.

**Convention used throughout:** every external claim carries a tier — **A** confident, **B** exists-verify, **C** the class is certain and the instance is a search target, **D** closed comparator. No link has been fetched; the tiers exist so that a reader can check rather than trust.

## Licence and contact

**Apache-2.0** — see [LICENSE](LICENSE). Use it, fork it, build something with it.

Mark Bruns · [markbruns.github.io](https://markbruns.github.io) · [github.com/MarkBruns](https://github.com/MarkBruns) · [x.com/MarkBruns](https://x.com/MarkBruns)

## About

MZB.me is about the future me — being [more obedient to the vision of the better Christian of me](https://suno.com/playlist/ded1e5b5-683d-4f76-851b-11c9c04f65a8) that my Creator wanted to become. This repository is the lab notebook: what I am building in 2027, why, and what would prove me wrong.

**Soli Deo gloria.**
