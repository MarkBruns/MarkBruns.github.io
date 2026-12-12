# Twenty journal topics — meta-cognition learned from AI performance engineering

> **The objective, shared by every document in this repository.** Serve the Lord by building **tools that build tools** — multi-plexed intentions compiled into artefacts, by knowledge-work toolchains durable enough to outlast the news cycle. *The Seabees of 1942 did not win the Pacific with firepower; they won it with the processes and toolchains that put the airfield, the fuel and the ammunition where the guns would need them. Ammunition follows logistics. Models are ammunition. Toolchains are logistics. This repository builds logistics.* **Nothing here is oriented around what was big news in 2026: the 2026 numbers appear only as dated baselines to beat.**

*Derived from a full read of `MarkBruns/ai-performance-engineering`: 20 chapters of benchmark pairs, the shared harness, the
95-row threat inventory, the research packages, the audits and reviews, seven agent skills, and the 121-tool MCP server.
Each topic takes one engineering mechanic and turns it on the mind. Three sentences each, so the list can be read at 04:30
and the best one started the same morning.*

---

## 1. The measurement contract for a mind

Before any optimization, an engineer writes down what a repeatable delta would look like — the KPI, the workload, the one
variable allowed to move. A man changes his life with no such contract and then argues with himself about whether it
improved. The article: what a personal measurement contract looks like, why the KPI must be named before the change, and
what happens to a year that never had one.

## 2. Validity profiles: the conditions under which your judgment holds

The repository attaches a validity profile to every run — the measurement conditions a result is valid under, and the
limitations that come with it. Personal judgment has the same structure and none of the documentation, which is why a
conclusion formed on four hours of sleep gets quoted in a boardroom six months later. The article: writing the validity
profile for your own conclusions, and refusing to use them outside it.

## 3. The 95 ways a benchmark lies, and the three you actually use

The repo inventories eleven categories and 95 rows of ways a benchmark can be gamed — cherry-picking, outlier injection,
variance gaming, cold start, background noise, metric gaming — each with the mitigation and a note on what the mitigation
does not cover. Every row has a personal twin, and nobody uses all 95: most men have three favourites and know none of
their names. The article: naming your three, and building the one gate that catches them.

## 4. Retired results: a ledger of killed beliefs

Claims that fail are marked retired, never deleted, so the same attractive idea does not get re-tested every eighteen
months. A man without such a ledger keeps re-running the same failed experiment with a new notebook and calls it a fresh
start. The article: the retired list as the most honest page in any record, and the discipline of a kill reason.

## 5. The composition test: a habit that helps an hour and wrecks the day

A kernel that wins in isolation and loses end-to-end is not a win, which is why the final chapter exists to check whether
optimizations compose or fight each other. Human improvements fail the same way: the early-morning discipline that ruins
the afternoon, the productivity system that consumes the week. The article: the composition test applied to a schedule, and
the three habits that failed it.

## 6. Baseline discipline: measuring the unoptimized self first

Chapter one is not an optimization, it is a baseline, kept runnable for every later comparison. Almost no one measures his
unimproved week before starting a new regime, which makes every later claim unfalsifiable. The article: how to take a
baseline of your own ordinary week, and what it exposes about the changes already in place.

## 7. Four budgets: setup, warmup, steady state, teardown

The harness separates setup from warmup from steady state from teardown, and treats moving work outside the timer as
cheating. A day has the same four budgets — preparation, the awkward first twenty minutes, the real work, and the recovery
that makes tomorrow possible — and most plans are destroyed by borrowing from the last one. The article: the four budgets
of a day, measured.

## 8. Arithmetic intensity: why reading without producing does not count as thinking

A kernel is memory-bound when it moves enormous data and performs almost no arithmetic, and the fix is to raise the work
per byte. Reading without producing is memory-bound cognition: high bandwidth, near-zero output, and no artifact to show
by Friday. The article: the arithmetic intensity of a study habit, and the fusion pass that converts pages into pages of
your own.

## 9. The KV cache of a mind: notes, re-derivation, and the prefill bill

Modern inference is fast because it caches attention over the whole conversation instead of recomputing it for every token.
A man with no notes pays full prefill on every thought and never sees the invoice. The article: the journal as a cache, the
cost of re-deriving what you already knew, and the difference between a note you reopen and a note you write for the file.

## 10. Disaggregation: research and writing are different hardware

Prefill is input-heavy and decode is output-heavy, and the current best practice runs them on separate machines, because
interleaving them wastes both. Reading for three hours while vaguely intending to write is the human version of that
mismatch, and it fails quietly. The article: routing intake and output into different blocks, and the evidence that the
interleaved week produces neither.

## 11. Routing: sending each question to the subsystem that can answer it

Serving systems route requests to the pool with the right cache, capacity and precision, and a wrong route costs more than
a slow answer. A man routes every question to the same tired verbal processor — himself, at the end of the day — and then
concludes the question was unanswerable. The article: which questions belong to the walk, which to the page, which to an
agent, and which to another person entirely.

## 12. Adaptive precision: the least rigor the decision requires

The later chapters run the same workload at lower precision where nothing important is lost, and keep full precision for the
decisions that carry consequences. Human cognition has the inverse failure: full ceremony for reversible choices and a
guess for the irreversible ones. The article: a precision policy for decisions, sorted by what it costs to be wrong.

## 13. Occupancy, divergence and ILP: open loops and branch-free thinking

Too few threads and the hardware idles; too many and it thrashes on context; branchy code pays for every path it does not
take. The mind has occupancy limits, divergence costs and a real benefit from independent chains of work it can resume
without reloading. The article: counting open loops the way an engineer counts warps, and pruning to the number you can
actually keep resident.

## 14. Verification, not timing: did it produce the right output

The harness checks workload equivalence and full-output agreement before it believes any speed figure, because a fast wrong
answer is not a result. A man measures how long he worked and never checks whether the output was right, then compounds the
error for a season. The article: the verification gates of a working day, and the outputs that were fast and wrong.

## 15. Expectations and regression alerts: the stored reference for a normal week

Each target keeps a stored performance expectation so a regression raises an alert instead of being discovered months later
in a bad mood. Without a stored reference every week is judged against a feeling, and the feeling is generous on Monday and
savage on Friday. The article: setting the expectation bands of a normal week, and what should page you at 06:00.

## 16. Artefact contracts and provenance: the run ID of a day

Every run leaves an identifier, logs, a manifest and hashes, so a result can be re-read and re-checked by a stranger. A day
leaves a memory, and the memory has been edited by the outcome it wants. The article: the minimum provenance for a personal
result — what was measured, with what method, under what conditions, on which date.

## 17. Anti-pattern enforcement: what a "clean benchmark" means for a thought

The harness blocks hot-path anti-patterns and follows imported helper code, so a clean measurement is harder to obtain than
it used to be. Thinking has its own hot-path anti-patterns: the early summary, the reused conclusion, the comfortable
question, the untested metaphor imported from another field. The article: a short list of cognitive anti-patterns and the
check that refuses them at the door.

## 18. The adversary: an agent that argues against your own record

The repository ships skills and an MCP server that make an agent productive inside a codebase; the same machinery can be
pointed at a journal, where it can count the things you will not count. The useful role is not assistant but adversary —
argue that the claim is false, using only my own records, and cite the entries. The article: what an agent found in six
months of notes that its author had decided not to see.

## 19. The privacy scrub: auditing what you leak about yourself

One of the repo's skills scans public repositories for hostnames, addresses and secrets before publication, because a
careless artifact publishes the thing you did not mean to share. A journal leaks the same way: coordinates, habits, names,
and the details that make a man findable. The article: the scrub you run before publishing, and the difference between
honesty and exposure.

## 20. The radar: a ranked backlog for thinking, with cost and evidence

The repo's radar ranks flat wins, regressions, weak memory cases and missing evidence, and emits a resumable runbook rather than a to-do list. A thinking backlog needs the same fields — expected information per hour, cost, dependency and the evidence that would move it up — or it becomes a list of attractive topics that never get sequenced. The article: this list, re-ranked as a radar with a date and a price on every row.

---

## If you only write five

| Order | Topic | Why this one first |
|---|---|---|
| 1 | **3. The 95 ways a benchmark lies** | names the enemy, and the enemy is not laziness |
| 2 | **9. The KV cache of a mind** | the practical argument for the journal, in one page |
| 3 | **10. Disaggregation** | changes how the week is blocked, immediately |
| 4 | **15. Expectations and regression alerts** | turns mood into a band, and a band into a signal |
| 5 | **18. The adversary** | the only instrument that does not share your blind spot |

**Writing rule for all twenty:** three sentences of introduction, then the measurement, then the number, then the one change
with a date on it. A topic that cannot produce a date is not a topic yet — it is a mood with a title.
