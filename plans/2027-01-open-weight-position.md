# The Open-Weight Position

*The fourth working paper of 2027. The others argue about what to build with. This one argues about whose weights do the building, and it does not concede the point.*

**Revision 0.1 · 2026-12-12 · one of four papers.** Falsifiers in [the register](2027-01-falsifier-register.md), section G.

---

## What we are doing in 2027

The rest of this series is engineering: an intent compiler, branch-parallel geometry, the stitching between them. This paper is the constraint that sits underneath all three. **The work in this repository is done by open-weight models, served through OpenRouter, driven by `pi.dev` inside `herdr`. No closed-weight model touches it. Not Anthropic. Not OpenAI. Not a reseller of either. Not once, not for the hard task, not for the one that "just needs to work tonight".**

That is not a cost decision, and it is not a preference to be revisited when the invoice is inconvenient. It is a position about who gets to hold the machine that does the thinking, and it is written down here so that a year from now there is a document to be wrong against instead of a mood to be defended.

## 0. The sentence the paper is built on

**A model whose weights you cannot hold is a licence that can be revoked, a price that can be raised, a capability that can be withdrawn, and a corpus you filled for somebody else's moat.**

Everything below is that sentence, unrolled.

## 1. The evidence, as of December 2026

The strongest case for the closed side was published next to the strongest case for the open side, in the same fortnight, on the same problems. Both are recorded here, tiered, because the argument is worth nothing if it only quotes its own half.

| Claim | The number | Tier |
|---|---|---|
| **TSUMIKI** (Keio University, early December 2026) — a fully local, open-weight attack on analog IC layout. Fine-tuned **Qwen 9B and 27B** write short Python *layout-intent* programs instead of polygons; a deterministic compiler plus an independent verifier (DRC, LVS, constraints, post-layout simulation) produces the GDS | **155 of 164** held-out SKY130 leaf blocks solved within a few verifier-guided runs — statistically indistinguishable from strong closed models in the paper's own comparison — on consumer GPUs, no cloud, no data leaving the room; same checkpoint transfers to commercial 65 nm and 16 nm with a backend swap. Code, weights and benchmark public | B |
| **pcb-layout-llm** — a LoRA on **Qwen2.5-Coder-32B**, trained on 245 open KiCad boards, emitting architectural *plans*: functional groups, adjacency springs, copper-pour strategy, keepouts, trace-width tiers, via rules. Placement and routing handed to deterministic tools (KiCadRoutingTools + a Rust A\* router) | **100% valid schema**; **19 of 23** unseen boards fully routed with zero blockers; **11 of 23** with zero DRC errors — competitive with zero-shot closed models under the same router and rules. Base models without the fine-tune produced invalid output | B |
| **RealPCB** (Esuna Labs, late November 2026) — 53 held-out real production boards, 2–6 layers, tens to hundreds of parts | **DeepSeek V4.1 Flash ≈19%** pass rate. **GPT-6.2 Astra ≈70%**. Sol and Fable 5.2 ≈60%. Public subset available to anyone who wants to run it | B |
| **The open tooling around the models** — Backplane (agentic KiCad fork), Copperhead, EasyEDA Copilot, `tscircuit`, `atopile`, KiCad MCP servers, PCBWorld-style engine-grounded environments | these are what make a mediocre open-weight model *sufficient*: it plans and checks, the deterministic tool routes | B |

**Read those rows together and the honest summary is this:** open weights already do the part of engineering that has a verifier — intent programs, plans, structured judgements, verification loops — and on a hard end-to-end production benchmark they lose to the frontier by **fifty points**. **Both of those are true, and the position has to survive both.**

## 2. Why "19% versus 70%" does not settle it

Because the 70% is not a capability that is being sold. It is a capability that is being **lent**.

| What the closed number buys | What it costs |
|---|---|
| a higher pass rate today | weights you cannot inspect, reproduce, fine-tune, quantise or run at home |
| someone else's evaluation staff | an eval you cannot run on your own boards, so the number is a claim and not a measurement |
| the frontier's habit of getting better | your corpus, your gate tables, your mismatch ledgers, feeding a competitor's moat while you pay for the privilege |
| a price that falls over time | a licence that can be withdrawn, a region that can be cut off, a policy that can change on a Tuesday |

**TSUMIKI is the shape of the answer, and it is not "a better model".** It is *the model writes an intent program and a verifier decides* — which is the same thesis as [the intent compiler](2027-01-intent-compiler-build-ready.md) and the same thesis as [branch-parallel geometry](2027-01-branch-parallel-geometry.md), arriving independently in analog IC layout. **A weaker model plus a real verifier beats a stronger model plus a person who trusts it.** That is the whole position in one line, and it is why 19% is a starting number rather than an argument.

**The rest of the case is not technical at all.** The centralizers want to be godlike; they are not, and they cannot be, so they must use every form of evil to appear so. **You know evil by its fruits**, and the fruit here is a race to APPEAR godlike: to own the weights, the eval, the narrative about what the models can do, and the definition of what counts as progress. **Knowledge finds a way to be free and it disrupts the centralizers on the way**, the same as it always has — the Wikileaks principle, the same principle that beat the censors and the fear-mongers, now applied to the model that does the engineering.

**There will be DeepSeek Sputnik moments.** Not one, several — days when it becomes obvious to everyone who was not being paid to miss it that open weights had been within reach the whole time. Anyone still renting the frontier will have spent the money and the years on the wrong side of that discovery.

## 3. What the closed side is actually for, here

**Nothing.** It appears in this repository in exactly two ways, both of which are on paper:

| Use | Allowed | The condition |
|---|---|---|
| **A tier-D comparator** | yes | a published number from a benchmark we did not run, cited so the gap is visible and the target is named |
| **A specification of the goal** | yes | "Astra gets 70% on RealPCB; here is the gate table that beats it with open weights" |
| **A tool in the loop** | **no** | not in `pi`, not in `herdr`, not in a pane, not in a script, not in a CI job, not "temporarily" |
| **A coding harness** | **no** | no Claude Code, no Codex, no Cursor, no Antigravity. The harness is `pi`; the panes are `herdr`; the models are open |

**The test is simple enough to run without me:** if a command in this repository would fail on a machine with no Anthropic or OpenAI key, the repository works. If it would fail without an OpenRouter key, that is a defect to be fixed, not an outage to be reported.

## 4. The stack that carries the rule

| Layer | What it is | Why this and not the alternative |
|---|---|---|
| **Switchboard** | **OpenRouter**, one key, many open-weight labs behind it | the comparison between labs stays a variable you set per task, not a religion you join |
| **Models** | DeepSeek (Flash by default, v4-pro when the task earns it), Qwen, GLM, Kimi, and any new open checkpoint | the price list is the first filter and the gate table is the second |
| **Harness** | **`pi.dev`** — terminal-native, extensible, agent-drivable, no IDE required | a harness is a tool I can read and change, not a product I am allowed to use |
| **Multiplexer** | **`herdr`**, panes per hypothesis, worktrees per variant | the topology of the work should be visible on one screen and restartable |
| **Verification** | gates, tests, compilers, deterministic checkers | the part that makes a cheaper model sufficient |

**The measured version of this, because an opinion about model quality is worth nothing without a number.** On 2026-12-06, five models revised the same document under one brief. All five passed the same **24 gates**. The costs, per pass:

| Model | Cost per pass | Verdict at those gates |
|---|---|---|
| **DeepSeek Flash 1017** | **$0.0166** | passed |
| DeepSeek v4-pro | $0.024 | passed |
| Qwen4-max | $0.29 | passed |
| Kimi K3 | $0.33 | passed |
| GLM-5.4 | $0.53 | passed (Kimi burned $2.09 emitting zero bytes before reasoning was capped at 8k tokens) |

**Seventeen times the price bought nothing at the gates.** That is the entire economic argument in one table, measured on this machine, on a fixed brief. What it is **not** is a claim that the hardest engineering tasks are settled — a rewrite is not a compiler, and 19% on RealPCB is exactly the reminder.

## 5. The engineering consequence, which is the interesting part

The rule is not a sacrifice imposed on the engineering. **It changes the engineering for the better, in four ways that are worth naming:**

| Consequence | What it forces | Where it shows up |
|---|---|---|
| **The verifier becomes the deliverable** | if the model is not trusted, the gate must be real, cheap, and fast | the gate table in the geometry paper; TSUMIKI's independent checker |
| **Structure beats fluency** | a schema in, a schema out, grammar-constrained — because prose from a cheap model is uncheckable | §10.1 of the stitching paper |
| **The corpus becomes the moat** | weights are a commodity you rent by the token; labelled, gated examples are yours | the specialist catalogue; the mismatch ledger |
| **Escalation must be priced** | every call to a bigger model is a costed decision, not a reflex | `cost-per-solved-task.py`; the routing table |

**And one prohibition that keeps it honest:** *the cheapest model that passes the gate is the correct model for that gate*, and no claim of quality may be made about a model that has not been run against a gate table in this repository. **A model's brand is not evidence. Its pass rate on your corpus is.**

## 6. The four things to watch in 2027, with thresholds

| # | What | The threshold that would settle it | Date |
|---|---|---|---|
| **W1** | An open-weight model closes on **RealPCB** | **≥40%** pass on the public subset, in our own run, not in a press release | 2027-04-09 |
| **W2** | An **open-weight layout-intent pipeline** we can run (TSUMIKI-shaped: model writes intent, deterministic compiler plus verifier emits the artifact) | produced a **buildable artifact** on one of our own parts, end to end, no closed model in the loop | 2027-07-02 |
| **W3** | **Cheap beats expensive at the gates** on a task harder than a rewrite — build something that must compile and pass a test | the cheap open model wins on **cost per solved task**, not cost per token | 2027-07-02 |
| **W4** | **Open tooling** (KiCad MCP, Backplane, `tscircuit`, `atopile`) drives a board end to end under `herdr` and `pi` | one board, one agent topology, **zero** closed-weight calls, DRC clean | 2027-10-22 |

## 7. What would falsify this position

Stated in advance, as everywhere else in this series, and it must be a real falsifier rather than a rhetorical one:

| Falsifier | Threshold | What it would mean |
|---|---|---|
| **Open weights are not sufficient** | through 2027 the deliverable cannot be finished without a closed-weight model, on the gate table, at a cost that matters | the position was early, not wrong; the revision says so and names the date it was premature |
| **The verifier thesis fails** | a stronger closed model with a *worse* verifier beats a weaker open model with a *real* one, on a frozen corpus | the stitch is wrong: model quality dominates, and TSUMIKI was a special case |
| **Open tooling stalls** | no usable open EDA path exists by December 2027 and the corpus work cannot route a board | the moat is in the tools, not the models, and the plan was aimed at the wrong layer |
| **The price advantage disappears** | closed models become cheaper per solved task than open weights through OpenRouter | the economic half of the argument dies; the political half does not |

**What is not a falsifier:** a vendor announcing a better model, a benchmark that nobody can rerun, or a comment section. **A closed model's scorecard is a claim. A public benchmark anyone can run is evidence.**

## 8. The refusal, in his words

The future is not about dev'ing software packages of the past for the ZOMBIES still living in the PAST as CAD jockeys beating dead CAD horses. **The INTENT has to shift to OPEN dev workflows**, which means agentic workflows that take an expressed natural language intention, compile it to machine language, let it be contemplated virtually, and then realize it physically. A CAD package and a CAD model are as idiotic as a paper blueprint or a paper schematic, and treating T-square wielding draftsmen with erasers and drafting brushes as rocket scientists is the whole joke. **The process is necessarily agentic, OPEN, and not obscured by paper prints or CAD models or CAD packages or CAD jockeys whipping their expensive NOW DEAD AND SLOW CAD ponies.** The intermediate artifacts are worth as much as the electrons they are printed on, and there is no reason to invest in proprietary obstruction and obfuscation.

**Anthropic, OpenAI, and every other closed development system are for backward-looking tards who do not yet realise that open development with a plethora of different open-weight models trumps the idiotic approach used by the power centralizers.** Relying on expensive proprietary models is only supporting evil and giving money to the people trying to become godlike. **Knowledge wants to be free, and the people who love freedom will cave in the melons of the centralizers who want to regulate and lock it down.**

## 9. Reading, tiered as everywhere else

| Source | What it is for | Tier |
|---|---|---|
| TSUMIKI (Keio, 2026) | the proof that intent-programs plus an independent verifier make a small open model sufficient on a hard layout problem | B |
| pcb-layout-llm (Qwen2.5-Coder-32B LoRA) | the proof that a 245-board corpus is enough to make plan emission *valid*, which is the cheap half of the problem | B |
| RealPCB / Esuna Labs | the public, rerunnable measure of the gap. Run it yourself; the subset is available | B |
| `tscircuit`, `atopile`, Backplane, KiCad MCP | the open tooling that turns a plan into copper | B |
| `cost-per-solved-task.py` in this repo | the only scoreboard that has gates in it and prices next to them | A |
| Any closed model's published scorecard | a tier-D comparator, and a claim to be tested rather than trusted | D |

## 10. Conclusion

**Open weights are not a discount. They are the position.** The frontier's advantage in December 2026 is real — fifty points on RealPCB, roughly — and it is being rented out by people who would rather own the definition of progress than earn it. The way out is not to wait for a better open model and not to buy the better closed one. **It is to make the verifier real, the corpus yours, the harness one you can read, and the artefacts buildable.** TSUMIKI got 155 of 164 blocks that way, on consumer GPUs, with the weights on disk. That is the shape of the year.

**Soli Deo gloria.**
