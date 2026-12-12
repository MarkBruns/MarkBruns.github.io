# The Falsifier Register — 2027

**One page per claim, a threshold, a date, and the evidence that would settle it. A falsifier without a threshold is a sentence; with one, it is an experiment.**

**Revision 0.1 · 2026-12-12 · reviewed 18 and 25 December 2026, then every 28 days from 15 January 2027 — thirteen reviews to 17 December 2027***

---

> **The objective, shared by every document in this repository.** Serve the Lord by building **tools that build tools** — multi-plexed intentions compiled into artefacts, by knowledge-work toolchains durable enough to outlast the news cycle. *The Seabees of 1942 did not win the Pacific with firepower; they won it with the processes and toolchains that put the airfield, the fuel and the ammunition where the guns would need them. Ammunition follows logistics. Models are ammunition. Toolchains are logistics. This repository builds logistics.* **Nothing here is oriented around what was big news in 2026: the 2026 numbers appear only as dated baselines to beat.**

## How to use this register

| Rule | What it means |
|---|---|
| **One owner** | every row has exactly one man's name. A row with two owners has none. |
| **A threshold, not an adjective** | "beats" is not a threshold; "*≥10% on the same corpus*" is. |
| **A verdict date** | the date the evidence exists, not the date the opinion forms. |
| **An evidence path** | where the number lives: a file, a gate table, a photograph, a log. If it has no path, it has no evidence. |
| **Five statuses only** | `open` · `at risk` · `falsified` · `supported` · `retired` |
| **Falsified is a result** | a falsified claim goes into the decision ledger and the paper gets a revision note. It does not get quietly edited. |
| **Unresolved twice = retired** | if the evidence does not exist by the second cycle after the verdict date, the claim is retired, not defended. |

**Review cadence:** the three December Fridays (18, 25, 31 December 2026), then **every 28 days — thirteen reviews in 2027**, each one the last Friday of its four-week block. The grid is anchored 28 days after the 18 December review, so the weekday never drifts: **15 January, 12 February, 12 March, 9 April, 7 May, 4 June, 2 July, 30 July, 27 August, 24 September, 22 October, 19 November, 17 December.**

### The thirteen reviews of 2027

| # | Date | What is due | The decision if nothing is due |
|---|---|---|---|
| **R1** | 2027-01-15 | owners assigned to all twenty rows; every evidence path named and checked for existence | rows still unowned are **retired** |
| **R2** | 2027-02-12 | **O1** — tier verification of the bibliography | re-tier, do not re-argue |
| **R3** | 2027-03-12 | evidence-collection check for **B1, T1** | if no data exists yet, the verdict date moves once, with a reason |
| **R4** | 2027-04-09 | **B1, T1, W1** | falsified, supported, or retired |
| **R5** | 2027-05-07 | **I1, T2** | as above |
| **R6** | 2027-06-04 | evidence check for the July batch | no new claims; no new protocols |
| **R7** | 2027-07-02 | **S3, S5, I2, I4, T3, B2, W2, W3** — the heaviest review of the year | first real revision: the papers change or the claims do |
| **R8** | 2027-07-30 | mid-year audit: is every verdict backed by a file? | a verdict from memory is struck to `open` |
| **R9** | 2027-08-27 | evidence check for the October batch | — |
| **R10** | 2027-09-24 | review the nulls: **T3** and any claim that has gone quiet | a quiet claim is a retired claim |
| **R11** | 2027-10-22 | **S2, I3, I5, B4, W4** | the design-theory claim gets its verdict here |
| **R12** | 2027-11-19 | drafting the 2028 register; role-up of unresolved rows | unresolved twice → retired |
| **R13** | 2027-12-17 | **S1, S2 (if moved), S4, B3, O2, W5**, and the annual seal of R1 | year-end: the register is closed and a new one opened |

**Why 28 days and not the calendar quarter:** a quarter is thirteen weeks, which drifts against the weekday; **28 days is four weeks exactly**, so the review is always a Friday, always the same Friday, and there are **thirteen of them in 2027**. There are no holidays here and nothing gets moved: **every fourth Friday, thirteen times, and a review that moves is a review that is skipped.**

---

## A. The Stitching Paper — five claims about the landscape

| # | The claim | The falsifier | Threshold | Evidence required | Verdict | Status |
|---|---|---|---|---|---|---|
| **S1** | The centre of gravity is the **intermediate representation**, not the language or the format | a vendor's moat is a proprietary **format**, and the IR is invisible to the customer | **2 independent products** where the switching cost is the file format, not the IR | a written analysis of two products, with the switching cost named | 2027-12-17 | open |
| **S2** | **Design theory is executable** — the traditions reduce to matrix / graph / rule set / constraint system / objective | the forty principles, encoded, produce variants that the gates **reject** | **≥100 generated variants**, **>80% rejected as unmakeable** | gate tables for 100 variants; the rule set that produced them | 2027-10-22 | open |
| **S3** | **Structured emission** (grammar-constrained IR) beats prose-plus-checker | on a frozen 20-schema corpus, prose+checker wins on cost per accepted artefact | **≥10% cheaper per accepted artefact**, same acceptance rate | the corpus, both pipelines, the cost table | 2027-07-02 | open |
| **S4** | **Stitching is the opportunity** — nobody ships the whole chain | one vendor ships sentence → cut list → built object in one product, adopted widely | **100+ shops** using it, publicly | adoption evidence, pricing page, case list | 2027-12-17 | open |
| **S5** | **The build package is the deliverable**, not the model | users given both a model and a procedure **ignore the procedure** | **<20%** of 10 user tests open the procedure at all | 10 recorded tests, with timestamps | 2027-07-02 | open |

---

## B. The Intent Compiler — five claims about the artifact

| # | The claim | The falsifier | Threshold | Evidence required | Verdict | Status |
|---|---|---|---|---|---|---|
| **I1** | A **stranger** can build from the procedure without asking a question | a novice is stuck at any step | **≥1 question in 3 of 5 builds** | video or notes of 5 builds, with every question logged | 2027-05-07 | open |
| **I2** | The **second project of a kind is measurably cheaper**, traceable to `lib/` | time or cost falls without a library change | **<10% cheaper**, or no `lib/` diff | two build logs, two cost sheets, one `git log` | 2027-07-02 | open |
| **I3** | **Three variants** (obvious / cheap / strange) improve the outcome | the obvious variant wins nearly always | **≥90%** of decisions choose variant A | 20 decisions, with the chosen variant recorded | 2027-10-22 | open |
| **I4** | The **unknowns register** prevents fabrication | a blocking unknown gets "resolved" by assumption | **>1 in 5 builds** | the register, cross-checked against the recipe | 2027-07-02 | open |
| **I5** | **Tolerances declared per process** (not inherited from the model) reduce rework | rework does not fall | rework rate **not lower than the previous project of the same kind** | two mismatch ledgers, compared | 2027-10-22 | open |

---

## C. Branch-Parallel Geometry — four claims about the workflow

| # | The claim | The falsifier | Threshold | Evidence required | Verdict | Status |
|---|---|---|---|---|---|---|
| **B1** | **Worktree per variant** beats one worktree and sequential work | parallel variant work costs more than it saves | **≥2× merge or conflict time** versus sequential | two quarters, conflict counts and minutes | 2027-04-09 | open |
| **B2** | **The gate table decides**, not a meeting | humans override the gate routinely | **more than 1 in 3** promotions needed an override | promotion log, with the override reason | 2027-07-02 | open |
| **B3** | **Text-first is required** for branch-parallel design | a binary CAD format gains reliable structured diff/merge and it is adopted for variants | **10+ projects** using it for parallel variants | a survey of 10 projects, with the tool named | 2027-12-17 | open |
| **B4** | **The corpus is the moat** | a big model plus generic rules matches gate accuracy without a corpus | **blind test on 20 parts**: equal accuracy, no labelled corpus | the 20 parts, both systems, the confusion matrices | 2027-10-22 | open |

---

## D. The six-day papers — three claims about transfer

| # | The claim | The falsifier | Threshold | Evidence required | Verdict | Status |
|---|---|---|---|---|---|---|
| **T1** | **Sleep is upstream** of Monday's capacity | eight weeks at 20:30 produces no change | **no ≥10% improvement** in Monday's RPE at the same output | 8 weeks of hours + RPE, same load | 2027-04-09 | open |
| **T2** | **Grip endurance transfers** to the clinch | the hold improves and the clinch does not | **20 kg hold +10 s with no change** in the 30 s clinch | two cards, four months apart | 2027-05-07 | open |
| **T3** | **Something transfers at all** (the null) | six probes flat for twelve weeks | **all six probes <5% movement** | the transfer ledger, two quarters | 2027-07-02 | open |

---

## E. The Open Geometry bibliography — two claims about the map

| # | The claim | The falsifier | Threshold | Evidence required | Verdict | Status |
|---|---|---|---|---|---|---|
| **O1** | The **tier system is usable** for a reader | Tier-A entries turn out wrong or archived | **>20% of Tier A wrong** on verification | the one-hour protocol run, per entry, with dates | 2027-02-12 | open |
| **O2** | 2027 is a **stitching year**, not an invention year | the year produces a new dialect stack outside CIRCT *and* a build-package benchmark | **both appear** | two public artefacts, dated | 2027-12-17 | open |

---

## F. The register's own falsifier

| # | The claim | The falsifier | Threshold | Evidence | Verdict | Status |
|---|---|---|---|---|---|---|
| **R1** | This register makes the work **honest** | the register is not reviewed, or verdicts are recorded without evidence | **any verdict marked `supported` or `falsified` without an evidence path** | the register itself | every review; annual seal 2027-12-17 | open |

**R1 is the row that matters.** A register that gets filled in from memory is a diary with columns; a register where every verdict points at a file is the only artefact in this repository that can make the other nineteen mean anything.

---

## G. The Open-Weight Position — five claims about whose weights do the work, and on what timetable

| # | The claim | The falsifier | Threshold | Evidence required | Verdict | Status |
|---|---|---|---|---|---|---|
| **W1** | An **open-weight model closes on RealPCB** | open weights stay at the December 2026 level all year | **≥40%** pass on the public subset | our own run of the public subset, dated, with the config | 2027-04-09 | open |
| **W2** | An **open-weight layout-intent pipeline** (model writes intent, deterministic compiler plus independent verifier emits the artifact) is sufficient for our own parts | no buildable artifact is produced without a closed model in the loop | **one part**, end to end, buildable, gate-clean | the recipe, the intent program, the verifier output, the artifact | 2027-07-02 | open |
| **W3** | **Cheap open weights beat expensive ones on cost per solved task** on a task harder than a rewrite — build something that must compile and pass a test | the cheap model wins on cost per token and loses on cost per solved task | the cheap open model wins by **any margin**, same gates | the task set, both cost sheets, the gate results | 2027-07-02 | open |
| **W4** | **Open tooling** (KiCad MCP, Backplane, `tscircuit`, `atopile`) drives a board end to end under `pi` and `herdr` | no open path exists, and routing a board requires a closed tool | one board, **zero** closed-weight or closed-tool calls, DRC clean | the repo, the run log, the DRC report | 2027-10-22 | open |

| **W5** | **Patience pays** — waiting for the open-weight turtle is cheaper than being early with the hare | by 17 December 2027 the gap has not closed **and** the wait has cost a deliverable | the year's spend against the year's built artefacts, in one table | the spend log, the artefact list, the gap series | 2027-12-17 | open |

**W5 is the row that stops section G becoming a religion.** Patience is a strategy with a bill attached; the day the bill arrives and nothing is built, the position was procrastination and the register says so in the same column where every other claim gets its verdict. **Patience without a clock is a mood. Patience with a clock is a bet.**

**The row that can falsify the whole repository is W1.** If open weights are still twenty points behind the frontier on real production boards in April 2027, then the fifth bet was early, and the honest revision says so — it does not quietly stop quoting the number. **A repository that refuses the closed model and hides the gap is doing the same thing as the vendor it refuses: selling a narrative instead of a measurement.**

---

## Blank template — for whatever comes next

| # | The claim | The falsifier | Threshold | Evidence required | Verdict | Status |
|---|---|---|---|---|---|---|
| | | | | | | open |

**The test for a new row:** *if the falsifier cannot be measured by one man with a stopwatch, a camera, a gate table or a git diff, it is not a falsifier — it is a preference, and it belongs in the paper's prose rather than in this table.*

---

**Soli Deo gloria.**
