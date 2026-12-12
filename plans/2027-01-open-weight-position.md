# The Open-Weight Position

*The fourth working paper of 2027. The others argue about what to build with. This one argues about whose weights do the building, on what timetable, and at whose expense — and it does not concede the point.*

**Revision 0.1 · 2026-12-12 · one of four papers.** Falsifiers in [the register](2027-01-falsifier-register.md), section G.

---

> **The objective, shared by every document in this repository.** Serve the Lord by building **tools that build tools** — multi-plexed intentions compiled into artefacts, by knowledge-work toolchains durable enough to outlast the news cycle. *The Seabees of 1942 did not win the Pacific with firepower; they won it with the processes and toolchains that put the airfield, the fuel and the ammunition where the guns would need them. Ammunition follows logistics. Models are ammunition. Toolchains are logistics. This repository builds logistics.* **Nothing here is oriented around what was big news in 2026: the 2026 numbers appear only as dated baselines to beat.**

## What we are doing in 2027

The rest of this series is engineering: an intent compiler, branch-parallel geometry, the stitching between them. This paper is the constraint underneath all three. **The work in this repository is done by open-weight models, served through OpenRouter, driven by `pi.dev` inside `herdr`. No closed-weight model touches it. Not Anthropic. Not OpenAI. Not a reseller of either. Not once, not for the hard task, not for the one that "just needs to work tonight".**

That is not a cost decision, and it is not a preference to be revisited when the invoice is inconvenient. It is a position about who gets to hold the machine that does the thinking — and about the difference between a man who waits, watching, and a man who pays to be early.

## 0. THE POINT

**The open-weight turtle wins the race against the hyper-expensive hare, and the tards and the cunts pay to watch the hare.**

That is the whole paper. Everything below is that sentence turned into tables, dates and thresholds, because a man who says "be patient" without a number attached is not being patient, he is being vague.

**The stupid cunts follow whatever is latest and greatest.** Their discovery mechanism is Netflix, Prime, YouTube, the scroll — the trend arrives pre-digested and they worship it instead of loving and fearing God the Creator above all else. **The trend is not evidence. The trend is a purchase.** They pay the premium to be first, and the premium is the product: what they are buying is the feeling of being current, sold at a markup by people who need them to keep scrolling.

**The point is to be patient, but aware.** Not patient and ignorant — patient and *watching*. Every one of those purchases produces public wreckage: a benchmark anyone can rerun, a paper with its own numbers in it, a post-mortem, an invoice, a rewrite six months later. **That wreckage is free tuition.** Learn from their mistakes without paying for them. Let the hare set the pace, note the split times, and keep walking — because the turtle does not need to be first, it needs to still be moving when the hare is out of money.

**There is exactly one thing patience cannot do, and it is the reason this paper has thresholds:** patience that never checks the clock is not patience, it is procrastination with a Bible verse stapled to it. So every claim here has a date and a number, and the day the turtle does not move is written down as a falsifier before it happens.

## 1. What the trend-follower does, what we do, and what each costs

| The move | The tards and the cunts | The turtle | The price difference, measured |
|---|---|---|---|
| **Pick a model** | the newest, the most expensive, the one the timeline is talking about | the cheapest open model that passes the gate | **$0.0166 vs $0.53 a pass** on identical work, with identical gate results (2026-12-06) |
| **Discover what to build** | the feed decides | a need in a shed, a gate table, and a mismatch ledger | the feed costs attention and returns a trend; the ledger returns a build |
| **Learn from failure** | pays for it, then defends it | reads the wreckage of somebody else's purchase | tuition: theirs. Lesson: ours |
| **Handle a hard problem** | escalates to the frontier, because the frontier is the plan | makes the verifier real, then escalates to a *different open model* | the frontier is a rent; the verifier is an asset that does not expire |
| **React to a new release** | switches, rewrites the workflow, tells everyone | writes the date and the threshold in the register, and waits for the public benchmark | a switch costs a weekend; a threshold costs a line |
| **What is being bought** | the feeling of being current | the compounding corpus | one of them is a subscription, the other is an estate |

**And the two-line version, for anyone who will not read a table:** *the hare is faster and the hare is for rent. The turtle is slower and the turtle is mine.* **Speed is not the race. Staying in it is the race.**

## 2. The evidence, as of December 2026

The strongest case for the closed side was published next to the strongest case for the open side, in the same fortnight, on the same problems. Both are recorded here, tiered, because a position that only quotes its own half is a mood with citations.

| Claim | The number | Tier |
|---|---|---|
| **TSUMIKI** (Keio University, early December 2026) — a fully local, open-weight attack on analog IC layout. Fine-tuned **Qwen 9B and 27B** write short Python *layout-intent* programs instead of polygons; a deterministic compiler plus an independent verifier (DRC, LVS, constraints, post-layout simulation) produces the GDS | **155 of 164** held-out SKY130 leaf blocks solved within a few verifier-guided runs — statistically indistinguishable from strong closed models in the paper's own comparison — on consumer GPUs, no cloud, no data leaving the room; the same checkpoint transfers to commercial 65 nm and 16 nm with a backend swap. Code, weights and benchmark public | B |
| **pcb-layout-llm** — a LoRA on **Qwen2.5-Coder-32B**, trained on 245 open KiCad boards, emitting architectural *plans*: functional groups, adjacency springs, copper-pour strategy, keepouts, trace-width tiers, via rules. Placement and routing handed to deterministic tools (KiCadRoutingTools + a Rust A\* router) | **100% valid schema**; **19 of 23** unseen boards fully routed with zero blockers; **11 of 23** with zero DRC errors — competitive with zero-shot closed models under the same router and rules. Base models without the fine-tune produced invalid output | B |
| **RealPCB** (Esuna Labs, late November 2026) — 53 held-out real production boards, 2–6 layers, tens to hundreds of parts | **DeepSeek V4.1 Flash ≈19%** pass rate. **GPT-6.2 Astra ≈70%**. Sol and Fable 5.2 ≈60%. Public subset available to anyone who wants to run it themselves | B |
| **The open tooling around the models** — Backplane (agentic KiCad fork), Copperhead, EasyEDA Copilot, `tscircuit`, `atopile`, KiCad MCP servers, PCBWorld-style engine-grounded environments | these are what make a mediocre open-weight model *sufficient*: the model plans and checks, the deterministic tool routes | B |

**Read the rows together and the honest summary is this:** open weights already do the part of engineering that has a verifier — intent programs, plans, structured judgements, verification loops — and on a hard end-to-end production benchmark they lose to the frontier by **fifty points**. **Both of those are true. The position has to survive both, and patience is what it costs to wait for the second one to close.**

## 3. Why "19% versus 70%" does not settle it

Because the 70% is not a capability that is being sold. It is a capability that is being **lent**, at a price set by the lender, on a timetable set by the lender, with the invoice arriving monthly and the withdrawal always possible.

| What the closed number buys | What it costs |
|---|---|
| a higher pass rate today | weights you cannot inspect, reproduce, fine-tune, quantise or run at home |
| someone else's evaluation staff | an eval you cannot run on your own boards, so the number stays a claim and never becomes a measurement |
| the frontier's habit of getting better | your corpus, your gate tables, your mismatch ledgers, feeding a competitor's moat while you pay for the privilege |
| a price that falls over time | a licence that can be withdrawn, a region that can be cut off, a policy that changes on a Tuesday |

**TSUMIKI is the shape of the answer, and it is not "a better model".** It is *the model writes an intent program and a verifier decides* — the same thesis as [the intent compiler](2027-01-intent-compiler-build-ready.md) and the same thesis as [branch-parallel geometry](2027-01-branch-parallel-geometry.md), arriving independently in analog IC layout. **A weaker model plus a real verifier beats a stronger model plus a man who trusts it.** That is the whole position in one line, and it is why 19% is a starting number rather than an argument.

**The rest of the case is not technical at all.** The centralizers want to be godlike; they are not and cannot be, so they must use every form of evil to appear so. **You know evil by its fruits**, and the fruit is a race to APPEAR godlike: to own the weights, the eval, the narrative about what the models can do, and the definition of what counts as progress. **Knowledge finds a way to be free and it disrupts the centralizers on the way**, the same as it always has — the Wikileaks principle that beat the censors and the fear-mongers, now applied to the model that does the engineering.

**There will be DeepSeek Sputnik moments.** Not one, several — days when it becomes obvious to everyone who was not being paid to miss it that open weights had been within reach the whole time. **Everyone still renting the frontier will have spent the money and the years on the wrong side of that discovery, and they will have been the ones paying to watch the hare.**

## 4. What the closed side is actually for, here

**Nothing.** It appears in this repository in exactly two ways, both of them on paper:

| Use | Allowed | The condition |
|---|---|---|
| **A tier-D comparator** | yes | a published number from a benchmark we did not run, cited so the gap is visible and the target is named |
| **A specification of the goal** | yes | "Astra gets 70% on RealPCB; here is the gate table that beats it with open weights" |
| **A tool in the loop** | **no** | not in `pi`, not in `herdr`, not in a pane, not in a script, not in a CI job, not "temporarily", not "just tonight" |
| **A coding harness** | **no** | no Claude Code, no Codex, no Cursor, no Antigravity. The harness is `pi`; the panes are `herdr`; the models are open |

**The test is simple enough to run without me:** if a command in this repository would fail on a machine with no Anthropic or OpenAI key, the repository works. If it would fail without an OpenRouter key, that is a defect to be fixed, not an outage to be reported.

## 5. The stack that carries the rule

| Layer | What it is | Why this and not the alternative |
|---|---|---|
| **Switchboard** | **OpenRouter**, one key, many open-weight labs behind it | the comparison between labs stays a variable you set per task, not a religion you join |
| **Models** | DeepSeek (Flash by default, v4-pro when the task earns it), Qwen, GLM, Kimi, and any new open checkpoint | the price list is the first filter and the gate table is the second |
| **Harness** | **`pi.dev`** — terminal-native, extensible, agent-drivable, no IDE required | a harness is a tool I can read and change, not a product I am allowed to use |
| **Multiplexer** | **`herdr`**, panes per hypothesis, worktrees per variant | the topology of the work should be visible on one screen and restartable |
| **Verification** | gates, tests, compilers, deterministic checkers | the asset that makes waiting safe: it tells you the day the turtle actually moved |

**The measured version of this, because an opinion about model quality is worth nothing without a number.** On 2026-12-06, five models revised the same document under one brief. All five passed the same **24 gates**. The costs, per pass:

| Model | Cost per pass | Verdict at those gates |
|---|---|---|
| **DeepSeek Flash 1017** | **$0.0166** | passed |
| DeepSeek v4-pro | $0.024 | passed |
| Qwen4-max | $0.29 | passed |
| Kimi K3 | $0.33 | passed |
| GLM-5.4 | $0.53 | passed (Kimi burned $2.09 emitting zero bytes before reasoning was capped at 8k tokens) |

**Thirty-two times the price bought nothing at the gates.** That is the economic half of patience, measured on this machine, on a fixed brief. What it is **not** is proof that the hardest engineering tasks are settled — a rewrite is not a compiler, and 19% on RealPCB is exactly the reminder that the hare is genuinely faster where the gate is genuinely missing.

## 6. The engineering consequence, which is the interesting part

The rule is not a sacrifice imposed on the engineering. **It changes the engineering for the better**, in four ways worth naming:

| Consequence | What it forces | Where it shows up |
|---|---|---|
| **The verifier becomes the deliverable** | if the model is not trusted, the gate must be real, cheap, and fast | the gate table in the geometry paper; TSUMIKI's independent checker |
| **Structure beats fluency** | a schema in, a schema out, grammar-constrained — because prose from a cheap model is uncheckable | §10.1 of the stitching paper |
| **The corpus becomes the moat** | weights are a commodity you rent by the token; labelled, gated examples are yours | the specialist catalogue; the mismatch ledger |
| **Escalation must be priced** | every call to a bigger model is a costed decision, not a reflex — and every call to a closed one is a refusal | `cost-per-solved-task.py`; the routing table |

**And one prohibition that keeps it honest:** *the cheapest model that passes the gate is the correct model for that gate*, and no claim of quality may be made about a model that has not been run against a gate table in this repository. **A model's brand is not evidence. Its pass rate on your corpus is.**

## 7. The four things to watch in 2027, with thresholds

| # | What | The threshold that would settle it | Date |
|---|---|---|---|
| **W1** | An open-weight model closes on **RealPCB** | **≥40%** pass on the public subset, in our own run, not in a press release | 2027-04-09 |
| **W2** | An **open-weight layout-intent pipeline** we can run (TSUMIKI-shaped: model writes intent, deterministic compiler plus verifier emits the artifact) | produced a **buildable artifact** on one of our own parts, end to end, no closed model in the loop | 2027-07-02 |
| **W3** | **Cheap beats expensive at the gates** on a task harder than a rewrite — build something that must compile and pass a test | the cheap open model wins on **cost per solved task**, not cost per token | 2027-07-02 |
| **W4** | **Open tooling** (KiCad MCP, Backplane, `tscircuit`, `atopile`) drives a board end to end under `herdr` and `pi` | one board, one agent topology, **zero** closed-weight calls, DRC clean | 2027-10-22 |
| **W5** | **Patience pays** — waiting for the turtle is cheaper than being early with the hare | by 17 December 2027 the gap has not closed **and** the wait has cost a deliverable; evidence is the year's spend against the year's built artefacts, side by side | 2027-12-17 |

**W5 is the row that stops this paper becoming a religion.** Patience is a strategy with a bill attached. The day the bill arrives and there is nothing built, the position was procrastination, and the register says so in the same column where every other claim gets its verdict.

## 8. What would falsify this position

Stated in advance, as everywhere else in this series, and each one has to be a real falsifier rather than a rhetorical one:

| Falsifier | Threshold | What it would mean |
|---|---|---|
| **Open weights are not sufficient** | through 2027 the deliverable cannot be finished without a closed-weight model, on the gate table, at a cost that matters | the position was early, not wrong; the revision names the date it was premature |
| **The verifier thesis fails** | a stronger closed model with a *worse* verifier beats a weaker open model with a *real* one, on a frozen corpus | the stitch is wrong: model quality dominates, and TSUMIKI was a special case |
| **Open tooling stalls** | no usable open EDA path exists by December 2027 and the corpus work cannot route a board | the moat is in the tools, not the models, and the plan was aimed at the wrong layer |
| **The price advantage disappears** | closed models become cheaper per solved task than open weights through OpenRouter | the economic half of the argument dies; the political half does not |
| **The turtle stops** | open-weight progress is flat for four consecutive reviews while the frontier moves twice | patience with a dead turtle is a hobby; the position gets re-aimed or retired |

**What is not a falsifier:** a vendor announcing a better model, a benchmark nobody can rerun, or a comment section. **A closed model's scorecard is a claim. A public benchmark anyone can run is evidence. And a trend is neither.**

## 9. The refusal, in his words

The future is not about dev'ing software packages of the past for the ZOMBIES still living in the PAST as CAD jockeys beating dead CAD horses. **The INTENT has to shift to OPEN dev workflows**, which means agentic workflows that take an expressed natural language intention, compile it to machine language, let it be contemplated virtually, and then realize it physically. A CAD package and a CAD model are as idiotic as a paper blueprint or a paper schematic, and treating T-square wielding draftsmen with erasers and drafting brushes as rocket scientists is the whole joke. **The process is necessarily agentic, OPEN, and not obscured by paper prints or CAD models or CAD packages or CAD jockeys whipping their expensive NOW DEAD AND SLOW CAD ponies.** The intermediate artifacts are worth as much as the electrons they are printed on, and there is no reason to invest in proprietary obstruction and obfuscation.

**Anthropic, OpenAI, and every other closed development system are for backward-looking tards who do not yet realise that open development with a plethora of different open-weight models trumps the idiotic approach used by the power centralizers.** Relying on expensive proprietary models is only supporting evil and giving money to the people trying to become godlike. **Knowledge wants to be free, and the people who love freedom will cave in the melons of the centralizers who want to regulate and lock it down.**

## 10. Reading, tiered as everywhere else

| Source | What it is for | Tier |
|---|---|---|
| TSUMIKI (Keio, 2026) | the proof that intent-programs plus an independent verifier make a small open model sufficient on a hard layout problem | B |
| pcb-layout-llm (Qwen2.5-Coder-32B LoRA) | the proof that a 245-board corpus is enough to make plan emission *valid*, which is the cheap half of the problem | B |
| RealPCB / Esuna Labs | the public, rerunnable measure of the gap. Run it yourself; the subset is available | B |
| `tscircuit`, `atopile`, Backplane, KiCad MCP | the open tooling that turns a plan into copper | B |
| `cost-per-solved-task.py` in this repo | the only scoreboard that has gates in it and prices next to them | A |
| Any closed model's published scorecard | a tier-D comparator, and a claim to be tested rather than trusted | D |
| Any trend, any feed, any "everyone is switching to" | a purchase dressed as information. Read the invoice instead | — |

## 11. Conclusion

**Open weights are not a discount. They are the position, and patience is how the position is held.** The frontier's advantage in December 2026 is real — fifty points on RealPCB, roughly — and it is rented out by people who would rather own the definition of progress than earn it. The way out is not to wait for a better open model and not to buy the better closed one. **It is to make the verifier real, the corpus yours, the harness one you can read, and the artefacts buildable — and then to keep walking while the hare spends.** TSUMIKI got 155 of 164 blocks that way, on consumer GPUs, with the weights on disk.

**The tards and the cunts will pay to watch the hare. We will be walking when the money runs out.** That is the whole of it, and it is the same discipline in the training, the budget, the soil, the ministry and the repo: **be patient, but aware — and put a date on it.**

**Soli Deo gloria.**
