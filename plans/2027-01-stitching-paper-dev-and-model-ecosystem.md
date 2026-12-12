# The Stitching Paper

**What the software-development ecosystem and the model ecosystem have to become by 2027 — where the holes are, who is closing them, and how the whole thing gets stitched to a physical build**

**Mark Bruns · 2026-12-12 · revision 0 · aimed at 2027. Companion to `2027-01-intent-compiler-build-ready.md`**

*Scope note: the design-theory material is five sections (§5–§9) because the subject is not one method but the whole body of design theory, the multi-agent workflows that would use it, and the small specialised models that would judge with it.*

*No link fetched; every project, paper and person named below carries a tier. **A** confident and active, **B** exists-verify, **C** the class is certain and the instance is a search target, **D** closed comparator.*

---

> **The objective, shared by every document in this repository.** Serve the Lord by building **tools that build tools** — multi-plexed intentions compiled into artefacts, by knowledge-work toolchains durable enough to outlast the news cycle. *The Seabees of 1942 did not win the Pacific with firepower; they won it with the processes and toolchains that put the airfield, the fuel and the ammunition where the guns would need them. Ammunition follows logistics. Models are ammunition. Toolchains are logistics. This repository builds logistics.* **Nothing here is oriented around what was big news in 2026: the 2026 numbers appear only as dated baselines to beat.**

## What we are doing in 2027

**You can compile a program for every machine on earth. You cannot compile an intention for any of them.** That asymmetry is the largest untouched piece of engineering left, and 2027 is the year we work on it.

The gap is not abstract. A man wants a bench that husks hazelnuts while he stands — from the scrap plywood in his shed, in one afternoon, for a hundred and twenty dollars. What he gets today is a free CAD package, six weeks of tutorials, a model he has no way to check, and a drawing nobody can build from. **The software became free. The capability did not.**

That is the whole problem in one sentence: we spent thirty years building tools that let experts describe geometry, and almost nothing on tools that let anyone **state an intent and receive instructions.** Meanwhile the software world learned to compile, to verify, and to parallelise — and the making world never got any of it.

So this is a build plan, in three parts, and each part is a paper you can read on its own.

**The Intent Compiler** — the deliverable is not a model. It is a **build package**: a machine program, a cut list, a procedure with checks, a bill, and an acceptance test. The agent's seven objects — needs, unknowns, decisions, variants, package, mismatch ledger, library. A pair of hands is a backend, and instructions are compiled for it.

**Branch-Parallel Geometry** — a variant is a branch, a branch is a worktree, a worktree is a pane, and a gate table decides instead of a meeting. No CAD package, no GitButler clone, no new SCM. Text is the model; the kernel is replaceable; the corpus is the moat.

**The Stitching Paper** — where the holes are, who is closing them, and why the centre of gravity has moved from languages to **intermediate representations**: fourteen design traditions that no machine can execute, eight multi-agent patterns older than the LLM, and the small specialised models that will do the judging.

**Four bets, and we are willing to be wrong about all four:**

1. That the missing layer is **a physical IR**, not a better kernel.
2. That **design theory is executable** — a matrix, a graph, a rule set, a constraint system, an objective — and that nobody has typed it.
3. That **judgement belongs to small, narrow, evaluated models**, and the generalist is a commodity.
4. That **the corpus is the moat** — fifty gated parts, a hundred build packages, a rule pack — and everything else can be bought, copied, or replaced next quarter.

**What will make this fail,** stated now so it can be recognised later: the variant explosion; the gate that is too slow to run; the specialist that was never evaluated on its schema; the beautiful model shipped as the deliverable; the plan that becomes the hobby.

**And the plan is already scheduled to be wrong.** This is revision zero. **Revision one lands on 18 December, revision two on 25 December, revision three on 31 December** — one per week, each a real revision, not a proofread. On 1 January 2027 we start work with a plan that has already been wrong twice and rewritten three times. **A plan that cannot survive its own December is not a plan; it is a mood with deadlines.**

**Read on if** you have ever handed someone a drawing and watched them build the wrong thing — or if you have ever wanted something made and been told to learn a package first. Ten thousand words is a fair price for the end of that.


## 1. What is being articulated

Three claims, and the paper is the argument for them.

**Claim one: the ecosystem's centre of gravity has moved from *languages* to *intermediate representations*.** MLIR did this for machine learning; Halide did it for image pipelines; CIRCT is doing it for hardware; e-graphs are doing it for rewriting. **Nothing has done it for physical design.** That is the largest hole in the landscape, and it is where a 2027 capability gets built.

**Claim two: the design-theory layer — fourteen traditions, from TRIZ to Axiomatic Design to QFD to Alexander to Taguchi — is the missing methodology, not a curiosity.** The software world reinvented *fragments* of it: dependency injection is the independence axiom; property tests are the information axiom; "trimming" is refactoring; patterns came from Alexander. **But not one of the fourteen has a maintained, open, machine-readable implementation**, which is why no agent can use any of them. §5–§6 survey the traditions and give each its executable form.

**Claim three: the model ecosystem is converging on *structured emission*, and that is the bridge.** A model that emits a typed IR — through grammar-constrained decoding, tool calls, and MCP — is a *compiler front end*, not a chatbot. Once the model emits IR, everything else in this paper becomes ordinary engineering.

**The one sentence:** *2027 is the year the model stops writing prose about the thing and starts emitting the IR that compiles to the thing — and the missing pieces are a design-theory library, a physical IR with dialects, and a benchmark of buildable deliverables.*

### 1.1 What this paper adds to the earlier one

| Section | The question it answers | Why it is separate |
|---|---|---|
| **§5** | which design traditions exist, and why software took none | the survey is broader than any one method |
| **§6** | how each tradition becomes a data structure | theory is unexecuted because it was never typed |
| **§7** | how multiple agents structure an engineering review | orchestration is a discipline older than LLMs |
| **§8** | why the judges should be *small, narrow and evaluated* | the generalist is a commodity; judgement is not |
| **§9** | how the three tiers stitch together, and what to measure | the architecture, with its metrics |

---

## 2. The five layers, and who owns them

| Layer | What it does | Who owns it today | The maturity | The gap |
|---|---|---|---|---|
| **1. Intent** | a human says what he wants, ambiguously | nobody; it is a conversation | **primitive** | no formalism for elicited needs beyond QFD, which is manual |
| **2. Spec** | requirements + acceptance tests + taboos | QFD, Axiomatic Design, C-K theory (all human) | **mature on paper, unused in code** | no machine-readable needs schema standard |
| **3. Recipe / IR** | a process-neutral program for making the thing | **nobody** — this is the hole | **absent for physical design** | MLIR exists; a geometry/process dialect does not |
| **4. Backends** | compile the IR to a machine, a cut list, a procedure | CAD vendors, CAM vendors, artisans | **fragmented** | no shared IR means every backend is a silo |
| **5. Verification** | prove the instruction before it is executed | Rust's verification stack, test tooling | **strong in software, absent in making** | no gate standard, no mismatch ledger format |

**Read the maturity column and the paper's structure follows:** layers 2 and 5 are solved in *theory and software*; layer 3 is the hole; layers 1 and 4 are craft.

---

## 3. Where serious software engineering is actually going

It is tempting to make this a list of compiler artefacts. That would be too narrow: **the things worth borrowing are not a set of tools but a set of directions.** Nine shifts, each with the evidence, and each with what it means for a compiler from an intention to a buildable thing.

### 3.1 The shift that matters most: languages are losing, intermediate representations are winning

| Evidence | What it shows |
|---|---|
| **MLIR** | one framework, *many* IRs, progressive lowering; the architecture that let a dozen dialects coexist instead of warring |
| **CIRCT** | MLIR applied to hardware — proof that a *physical* domain can be given a dialect stack |
| **Triton, IREE, XLA** | domain front ends that exist only because the IR underneath is shared |
| **Mojo / MAX** | a Python-family surface over MLIR, because adoption follows syntax and performance follows IR |

**The counter-evidence, which must be respected:** TypeScript won the application layer; Python won the glue; nobody adopted a new notation for its own sake. **The rule that follows: a familiar surface gets adoption, a real IR gets capability, and a project needs both.** For us: the client's own words and eight verbs on top (§5 of the intent paper), a typed recipe IR underneath.

**What it means for the build:** *do not design a language; design a dialect.* The surface can be plain English plus `cut/join/form/place/finish/plant/seam/test`; the IR is where the engineering lives.

### 3.2 Verification is becoming the product, not the afterthought

| Layer | What is now normal in serious shops | What it is for |
|---|---|---|
| **Types + borrow checker** | Rust as the default for new systems code | rejecting a class of bug before review |
| **Property tests** | `proptest`, Hypothesis-style generators | invariants instead of examples |
| **Fuzzing** | `cargo-fuzz`, OSS-Fuzz as a service | the inputs nobody imagined |
| **Mutation testing** | `cargo-mutants` | whether the tests would notice a change |
| **Model checking** | Kani, Verus, Creusot, Prusti | proving a bounded claim, not hoping |
| **Reproducible builds** | Nix, Buck2, hermetic toolchains | "it built" means "it builds" |
| **Supply chain** | SLSA-style provenance, signed artefacts, `cargo-deny` | knowing what actually shipped |

**The direction:** *verification is moving from a specialist activity to a compiler pass.* The agent writes; the toolchain rejects; the model checker proves; the manifest signs. **For a physical compiler this is the whole trust story**, and it is why the build package is a *signed* artifact (§13).

**And the honest limit:** verification is cheap where claims are local and expensive where they are global. *"This mass property is right"* is provable. *"This design is good"* is not. **A 2027 build compiler should be able to prove the first and must never pretend to the second.**

### 3.3 Protocols are beating frameworks

| The protocol | What it replaced | Why it matters to us |
|---|---|---|
| **LSP / DAP** | IDE-specific integrations | one interface, many tools — the model for a capability server |
| **MCP** | bespoke tool glue per model vendor | an agent can be given a kernel, a mesher, a solver without a rewrite |
| **A2A-style agent protocols** | proprietary orchestration | agents from different shops can hand off work |
| **OpenAI-style tool calling / JSON schema** | prompt-shaped output | the schema is the contract |

**The direction:** *the unit of integration is a tool with a schema, not a library with a framework.* **For the build:** one MCP server per capability (`geom`, `mesh`, `fea`, `eda`, `cam`, `viz`), each returning JSON with a `gates` array (§8 of the intent paper). **The protocol is the portability.**

### 3.4 Branch-parallel development is becoming ordinary

| Practice | Status in serious shops | Why it is spreading |
|---|---|---|
| **`git worktree`** | increasingly standard for agent work | one directory per task, no stashing |
| **Jujutsu (`jj`)** | growing fast among power users | mutable history, first-class conflicts |
| **Stacked diffs** (`git-branchless`, Graphite-style) | standard in large monorepos | review in small pieces |
| **Agent-in-worktree** | the emerging default | isolation without coordination |

**The direction:** *parallel work becomes the default, and merge becomes the scheduling problem.* **For the build:** a variant is a branch (§7 of the branch-parallel paper), because that is exactly what concurrent exploration is.

### 3.5 Evals are becoming the engineering discipline

| Era | What "good" meant | The artefact |
|---|---|---|
| 2015 | it compiles, tests pass | CI |
| 2020 | it deploys | CD |
| 2025 | it passes a benchmark | SWE-bench, terminal-bench |
| **2027** | **it solves the task at a measurable cost** | **cost per solved task on a frozen corpus** |

**The direction:** *eval-driven development* — write the eval before the feature, keep the corpus frozen, and report the cost. **It is the same discipline as the training papers in this repo** (six numbers, once a month), applied to software.

**What is still missing, and it is our hole:** no eval for *did a human make the thing.* No benchmark of build packages. **The corpus is the moat, again.**

### 3.6 Agents are juniors with infinite patience and no memory — and that is the design constraint

| What agents do well today | What they do badly today | The implication |
|---|---|---|
| greenfield scaffolding | long-horizon coherence | **spec-driven development**: plan → tasks → verify |
| refactors with tests | performance tuning | keep humans on the profiler |
| schema and test generation | security reasoning | gates, not vibes |
| documentation | dependency upgrades | pin, vendor, automate |
| search and synthesis | knowing when to stop | the acceptance test decides |

**The direction:** *the job shifts from writing code to writing specifications, gates and harnesses* — which is precisely the "harness engineering" this repo has been doing all year. **The agent is not the engineer; the harness is.**

### 3.7 Heterogeneous compute, and the compiler's return

The GPU/accelerator era made compilers commercially relevant again: **Triton** because hand-written kernels do not port; **IREE** because deployment targets proliferated; **MLIR** because no single IR could serve all of them; **ROCm** because the second vendor matters.

**What it means for a build:** the geometry kernel of 2027 will run on **CPU, GPU and WASM** from one description, because the mesh and the SDF evaluate fine in parallel. **A kernel that cannot be lowered to all three will be a kernel for one machine.**

### 3.8 Local-first, and provenance as a feature

| Trend | Evidence | Why we care |
|---|---|---|
| small models run locally | `llama.cpp`, MLX, ROCm paths | a verifier in the loop that costs nothing per call |
| open weights with licences | several families, several licences | you can name the weights in a manifest |
| offline/air-gapped workflows | regulated industry, rural shops | a workshop with no internet is a normal workshop |
| signed artefacts | SLSA-style provenance | the build package can be *audited* |

**The direction:** *the capability moves to the edge, and the paperwork becomes the differentiator.* **A build package with a manifest is a product; without one it is a rumour.**

### 3.9 The commoditisation line: what is cheap now, what is still expensive

| Now cheap | Still expensive | The strategic read |
|---|---|---|
| code generation, boilerplate, scaffolding | **specification** — knowing what to build | the money moves up the stack |
| tests, docs, migrations | **verification** — proving it correct | gates are the product |
| search, summarisation, translation | **taste** — choosing among good options | the corpus and the rule pack |
| CRUD, glue, config | **performance** — the last 10× | compilers and profilers |
| prototype UI | **integration** — making five systems agree | the protocol layer |

**The line that follows:** *an agent makes the cheap things free and the expensive things visible.* **If your plan is to sell the cheap things, the plan is over. Our plan is to own the expensive ones: spec, gates, corpus, corpus, corpus.**

### 3.10 Five predictions for 2027, with probabilities and falsifiers

| # | Prediction | P | What would falsify it |
|---|---|---|---|
| 1 | **MLIR-style dialect stacks appear outside compilers** — at least one serious non-compute domain (hardware already; expect graphics, robotics, or geometry) | 0.7 | 2027 ends with no new dialect stack outside CIRCT/MLIR-adjacent work |
| 2 | **Structured emission becomes a first-class model mode**, measured per schema | 0.8 | models that emit prose plus a checker keep winning |
| 3 | **Agent-worktree parallelism becomes the default** in serious teams | 0.7 | agents stay single-session and in-IDE |
| 4 | **Verification tooling becomes a CI default** for agent-written code (mutation + property + model checking on critical paths) | 0.6 | verification stays a specialist boutique |
| 5 | **No public benchmark of buildable deliverables appears** | 0.75 | someone ships one and it gets adopted |

**The fifth is the one to bet against us on.** It is also the one that would make this whole programme unnecessary — because if someone else scores "did it get built", the market finds the answer without us.

---

## 4. Modular and the compiler lesson: what to copy, what to refuse, what to expect

### 4.1 What Modular actually is

| Element | What it is | Tier |
|---|---|---|
| **Mojo** | a Python-family language with systems-level control, compiled through MLIR | A (language exists; verify current stability) |
| **MAX** | a platform for model serving and kernels, with a graph compiler | A/B |
| **The thesis** | "AI infrastructure sprawl" — too many frameworks, one machine; unify with one language and one compiler | A |
| **The lineage** | Lattner: LLVM → Clang → Swift → MLIR → Modular | A |
| **The openness** | partial, and moving; verify the boundary on the day you depend on it | A |

**Why it belongs in this paper:** it is the only serious attempt to *unify authoring and compiling for a hard domain*, and its architecture — **familiar surface, one IR, many targets, deployment included** — is the pattern a physical compiler needs.

### 4.2 The three things it proves

1. **Adoption follows syntax.** A Python-family surface over an unfamiliar compiler got attention that a new notation would not have.
2. **One IR, many targets is the only scalable answer** to hardware heterogeneity. The alternative — one language per accelerator — is the sprawl it is arguing against.
3. **Deployment is part of the compiler's job.** A compiler whose output cannot be served is a demo.

### 4.3 The four things it does not solve

| Not solved | Why it matters to us |
|---|---|
| **A physical domain** | AI infrastructure's sprawl is *frameworks*; making's sprawl is *formats*. Different problem, different dialects |
| **Verification** | speed and portability are not correctness; a kernel that runs fast and is wrong is fast and wrong |
| **Provenance and licensing** | a partially open stack is a dependency with a negotiation attached |
| **The corpus problem** | no amount of compiler elegance replaces 5,000 labelled examples |

### 4.4 The compiler lineage, and what each contributes to a physical compiler

| Piece | Contribution | What we take |
|---|---|---|
| **LLVM** | the shared-backend proof | one IR can serve many machines |
| **Clang / Swift** | surface ergonomics for a hard domain | familiar syntax, strict diagnostics |
| **MLIR** | dialect pluralism + progressive lowering | **the architecture of our recipe IR** |
| **Halide** | algorithm/schedule separation | **what to make vs how to make it** |
| **Triton** | a domain DSL that got adoption | eight verbs, not four hundred functions |
| **TVM / XLA / IREE** | autotuning, graphs, deployment | schedule search; one program, many targets |
| **CIRCT** | MLIR for a *physical* artefact | **the existence proof that our domain is doable** |
| **egg / e-graphs** | complete rewriting | **variant generation as saturation** |
| **Souper** | SMT-based search for a better form | prove the variant is better |
| **Kani / Verus** | machine-checked claims | **the trust layer for agent-written code** |

### 4.5 Best guess for 2027

| The guess | Why | The implication for us |
|---|---|---|
| **Compilers become agent-operated**: the model writes passes and dialect ops, the compiler checks them | the toolchain already rejects bad code faster than a reviewer | **design for agent-authored dialects**, not human-authored grammars |
| **Dialects proliferate outside compilers** — hardware first, then other physical domains | CIRCT proved the pattern | **be early to the geometry dialect** |
| **The LLM-front-end / compiler-back-end split becomes standard** | structured emission + a real IR is the only combination that verifies | our recipe IR is the boundary |
| **Verification becomes a pass**, not a phase | Kani/Verus mature; eval culture spreads | gates run in CI, continuously |
| **The "IR wars" stay unresolved** — no universal IR | MLIR's own history | **pluralism, by design** |

### 4.6 What we copy, and the anti-pattern we refuse

**Copy:** a small typed dialect set; progressive lowering to backends; a pass manager (gates as passes); a cost model that ranks variants; a familiar surface over the IR; deployment as part of the pipeline.

**Refuse:** rewriting the kernel. **Modular did not rewrite PyTorch; it built a compiler that speaks to the hardware. We should not rewrite OCCT; we should build the IR that speaks to it** — and to Manifold, Truck, a slicer, a cut-list optimiser, and a pair of hands.

**The sentence that closes the section:** *the compiler lesson of 2026 is that the winning artefact is the intermediate representation, and the losing artefact is the notation. We are building an IR, shipping it with eight verbs, and letting the notation be English.*

---

## 5. The design-theory landscape: fourteen traditions, and why software took none of them

The temptation is to lead with TRIZ, because it is the most quoted and the most teachable. **TRIZ is one tradition among fourteen**, and the real finding is that *the entire body of design theory is unexecuted* — not because it is wrong, but because nobody ever wrote it down as data.

| # | Tradition | Its core idea | What it produces | Machine form it wants |
|---|---|---|---|---|
| 1 | **TRIZ** (Altshuller) | contradictions are the engine of invention; solutions repeat across domains | principles, matrix, IFR | rewrite rules + lookup table + objective |
| 2 | **Axiomatic Design** (Suh) | independence of functional requirements; minimum information | design matrix, coupling analysis | sparse matrix + rank/independence check |
| 3 | **QFD / House of Quality** | the voice of the customer maps to engineering characteristics, with weights and conflicts | the matrix, with competitive benchmarking | weighted bipartite matrix |
| 4 | **C-K theory** (Hatchuel & Weil) | design is the joint expansion of concept and knowledge spaces | the C→K partition | partition/expansion search over a space |
| 5 | **Pahl & Beitz / VDI 2221** | a staged procedure from requirements to embodiment | the stage machine, the morphology | state machine + checklist |
| 6 | **Function–Behaviour–Structure** (Gero) | an artefact is three linked models | FBS diagrams | typed tripartite graph |
| 7 | **Design rationale** (IBIS, Toulmin) | decisions are arguments: issue, position, evidence | the rationale network | argument graph, append-only |
| 8 | **Pattern languages** (Alexander) | recurring solutions to recurring problems, in context | patterns, and *Notes on the Synthesis of Form*'s decomposition | graph partitioning / clustering |
| 9 | **Morphological analysis** (Zwicky) | enumerate independent parameters and their options | the morphological box | cartesian product + pruning |
| 10 | **Set-based concurrent engineering** (Toyota; Ward, Sobek, Liker) | keep sets of alternatives alive; eliminate by evidence, not by opinion | the design set, the trade-off curves | parallel variant sets + dominance filters |
| 11 | **Robust design / DoE** (Taguchi, Fisher) | design so that variation does not destroy function | loss function, orthogonal arrays | scalar loss + experiment design |
| 12 | **DFX family** | manufacturability, assembly, reliability, cost as first-class constraints | checklists, rule sets | predicate library |
| 13 | **Tolerance analysis** | the stack-up decides whether it assembles | worst-case and statistical stacks | constraint system / Monte Carlo |
| 14 | **Design as ill-structured search** (Simon) | satisficing under bounded rationality; problems are not given, they are made | the problem frame | search with an acceptance threshold |

**The three findings, in order of how much they matter.**

1. **Zero of the fourteen has a maintained, open, machine-readable implementation.** Three have commercial ones — QFD tooling, DFM checkers inside CAD suites, tolerance software — and all three are closed. **The knowledge is older than the software, and it is not in the software.**
2. **They are not competitors; they are layers.** TRIZ generates, Axiomatic judges, QFD elicits, C-K searches, Pahl & Beitz schedules, FBS structures, IBIS records, Alexander decomposes, Zwicky enumerates, set-based keeps options alive, Taguchi measures robustness, DFX constrains, tolerance analysis proves assembly, Simon sets the stopping rule. **A compiler needs all fourteen and currently has none.**
3. **The one tradition software *did* absorb is Alexander's**, through the pattern movement — and it absorbed the *catalogue* while discarding the *decomposition method* (the graph partitioning in *Notes on the Synthesis of Form*), which is precisely the part a design compiler needs. **[verify the edition and the method's details]**

### 5.1 Which tradition answers which layer

| Layer (§2) | The traditions that speak to it | The one that must be encoded first |
|---|---|---|
| **1. Intent** | QFD, C-K, IBIS | **QFD** — it is already a matrix |
| **2. Spec** | Axiomatic Design, Pahl & Beitz, DFX | **Axiomatic Design** — two axioms, computable |
| **3. Recipe / IR** | FBS, Alexander, morphological analysis | **FBS** — it is already a graph |
| **Variant generation** | TRIZ, set-based CE, C-K | **TRIZ** — it is already a rule set |
| **Verification** | tolerance analysis, Taguchi, DFX | **tolerance analysis** — it is already a constraint system |
| **Decision** | Simon, set-based CE, value engineering | **set-based CE** — dominance is a filter |

**The encoding order that follows:** QFD → Axiomatic → FBS → TRIZ → tolerance → the rest. **Six artefacts, each one a data structure, each one an afternoon's work, and all six currently missing.**

---

## 6. Making design theory executable: five forms, four compiler targets

Design theory has been stuck in prose because **its artefacts were never given a type**. There are exactly five executable forms, and everything in §5 reduces to one of them.

| Form | What it is | Traditions that speak it | The algorithm | The cost |
|---|---|---|---|---|
| **Matrix** | requirements × characteristics, or FRs × DPs | QFD, Axiomatic Design | independence check, information content, coupling detection | sparse linear algebra |
| **Graph** | nodes are functions/parts, edges are flows/decisions | FBS, Alexander, IBIS, C-K | partitioning, clustering, reachability, cycle detection | graph algorithms |
| **Rule set** | predicates with preconditions and rewrites | TRIZ, DFX, pattern languages | e-graph saturation, forward chaining | rewrite search |
| **Constraint system** | variables, bounds, tolerances | tolerance analysis, Axiomatic coupling | CSP/SMT solve, unsat cores, Monte Carlo | solver time |
| **Objective** | a scalar to minimise | IFR, Taguchi loss, value engineering | search / optimisation | evaluations |

### 6.1 The four compiler targets

| Target | Input | Output | Why it is the right unit |
|---|---|---|---|
| **Spec compiler** | the client's words + QFD weights | FRs, independent tests, taboos | it is the only artefact that can be *checked by the client* |
| **Variant generator** | recipe IR + rule set + contradiction index | N alternatives, each justified | it replaces "ask the model for ideas" with a search |
| **Gate compiler** | DFX rules + tolerances | predicates over the artefact | it is the only thing that can reject a design |
| **Cost model** | material, time, skill, risk | a scalar + a Pareto front | it is the only thing that can *rank* variants |

**The sentence to keep:** *a design theory becomes software the moment its artefact gets a type: a matrix, a graph, a rule set, a constraint system, or an objective.* **Everything else is commentary.**

### 6.2 Three worked encodings, to show it is an afternoon and not a thesis

**Axiomatic Design as a matrix check.** Write the FR→DP matrix, then test coupling: a design is *uncoupled* if the matrix can be permuted to lower-triangular; *decoupled* if not. That is a **permutation + triangularity test**, twenty lines of code, and it catches the "each gate tests two requirements" failure that ruins most acceptance lists.

**TRIZ as a rewrite.** Each principle becomes a rewrite with a precondition over the recipe IR:

```
rule segmentation:      part(p) where p.span > A  ->  parts(p1..pn) with join(p1..pn)
rule merging:           parts(p,q) where p.func == q.func -> one(p,q)
rule trimming:          part(p) where p.func in others -> delete(p) + assign(p.func, others)
rule separation_time:   conflict(c) where c.params overlap in time -> sequence(p, q)
rule prior_cushioning:  load(p) where shock -> insert(compliance, between)
```

**Taguchi loss as a gate.** Loss = k·(y − target)², so a part that is "in tolerance" but off-target can be *worse* than one that is slightly out but centred. **That single line turns a pass/fail gate into a cost curve**, and it is the cheapest sophistication available.

### 6.3 The bench, encoded

| Step | Tradition | The artefact | What it found |
|---|---|---|---|
| needs → weights | QFD | a 9×6 matrix | "no kneeling" outranked cost, which changed the whole design |
| weights → tests | Axiomatic | FR×DP matrix | two acceptance tests were coupled (height and build time) and had to be split |
| tests → structure | FBS | function/behaviour/structure graph | the drum's function had two structures; the graph made the choice explicit |
| structure → variants | TRIZ | 6 rewrites | *segmentation* produced the knock-down version; *trimming* removed the foot lever |
| variants → decision | set-based + loss | dominance filter + loss curve | the cheap variant was dominated, not rejected |
| decision → proof | tolerance stack | worst-case + Monte Carlo | the 1.5 mm tolerance was 4× tighter than needed, which cut cost |

**Six traditions, six artefacts, one bench.** And the whole table is *reproducible* — which is the definition of a compiler.

---

## 7. Multi-agent engineering workflows: eight patterns, and the one that matters

Multi-agent systems are older than LLMs — **Hearsay-II's blackboard was 1970s speech recognition; the Contract Net Protocol is 1980** — and the engineering literature has a vocabulary the agent world has largely reinvented badly.

| # | Pattern | How it works | Precedent | Failure mode |
|---|---|---|---|---|
| 1 | **Pipeline** | stages, each a specialist, handing off artefacts | assembly lines; MetaGPT's SOPs | errors compound silently |
| 2 | **Blackboard** | shared state, specialists contribute opportunistically | Hearsay-II (1977) | nobody owns the result |
| 3 | **Contract net / market** | tasks auctioned; agents bid on capability and cost | Smith (1980) | bidding is theatre if capability is unmeasured |
| 4 | **Supervisor / hierarchy** | one planner decomposes and dispatches | Magentic-One, most "manager" agents | the planner's errors are unreviewed |
| 5 | **Debate / adversarial** | a generator and a critic, iterating | design review; red teams | the critic drifts into style |
| 6 | **Society of specialists + router** | many narrow agents, a router picks | mixture-of-agents; SLM panels (§8) | routing cost, and no accountability |
| 7 | **Parallel sampling + tournament** | N attempts, a judge picks | best-of-N; sampling with verifiers | judging is the bottleneck |
| 8 | **Human review gates** | the workflow stops at defined sign-offs | every regulated industry | gates become rubber stamps |

**The pattern that actually matters for making things: number 8, made expensive.** The engineering professions did not converge on review gates by accident; they converged because **a design that is not reviewed by a named person is a design nobody will stand behind.** So the agent workflow needs what §13 calls a *decision ledger*, with a `reviewed_by` column, and a rule that **no build package ships without one.**

### 7.1 The four roles, and why the separation is the whole trick

| Role | Its authority | What it may change | The evidence it must produce |
|---|---|---|---|
| **Builder** | propose | the recipe | a gate table |
| **Verifier** | reject | the gates and the corpus | a failing test |
| **Standards keeper** | cite | the rule pack (codes, DFX) | the clause, quoted |
| **Records keeper** | record | the ledger | the entry, with a date |

**The asymmetry that makes it safe:** *the builder cannot relax the gate, and the verifier cannot fix the model.* That single separation is the difference between a review and a rubber stamp, and it is the most important sentence in this section.

**What is missing in 2026, and would be worth building in 2027:**

| Missing | Why it matters |
|---|---|
| **A review-gate protocol** (who signs, what they saw, what they can veto) | without it, "multi-agent" means "nobody is responsible" |
| **A cost ledger per agent** | parallel agents multiply cost invisibly |
| **An audit format** for a design decision | the ledger exists in nobody's tool |
| **A capability manifest** per agent (what it is allowed to touch) | the difference between a team and a swarm |

---

## 8. Small specialised technical models: why the future is narrow

The second half of the brief: agents pulling from **highly specific, specialised small language technical models.** This is not a budget compromise; it is the correct architecture for engineering judgement, for five reasons.

| Reason | The argument | The number to watch |
|---|---|---|
| **Scope** | a narrow model on a schema can be *accurate*; a broad model on prose cannot be *checked* | accuracy on a held-out set, per schema |
| **Cost** | local 1–7B models make a gate check affordable per artefact | cost per solved task |
| **Latency** | a verifier in the loop must answer in under a second | p95 latency |
| **Provenance** | you can name the weights, the data and the eval | a versioned model card |
| **Determinism** | grammar-constrained output is reproducible in structure | valid-IR-on-first-try rate |

### 8.1 The engineering SLM catalogue that should exist by 2027

| Specialist | Input schema | Output | Its measurable job |
|---|---|---|---|
| **G-code critic** | G-code + machine profile | violations list | flags rapid-through-part, wrong feed, missing coolant |
| **DFM critic** | mesh + process | rule violations | catches min-wall, draft, undercut |
| **Schema validator (STEP/IFC)** | file + profile | conformance report | catches the 20 mistakes that break import |
| **Tolerance explainer** | stack + process | required tolerance per feature | turns a stack into a spec |
| **Code-clause retriever** | question + jurisdiction | clause + quote + confidence | answers "what does the code require" with a citation |
| **Procedure writer** | recipe + skill level | steps with checks | produces instructions a novice can follow |
| **Gate summariser** | gate JSON | one paragraph + the decision | turns a table into a sentence a human reads |
| **Planting advisor** | site + species + zone | guild + schedule + gates | produces a plan that survives winter |

**The architectural claim, stated plainly:** *a specialist is a compiler pass, not a chatbot.* It has a schema in, a schema out, a held-out eval, and a cost. **If it cannot be evaluated, it is not a specialist; it is a personality.**

### 8.2 How a specialist is actually made, and what it costs

| Step | The work | The cost | The failure if skipped |
|---|---|---|---|
| 1. **Corpus** | 500–5,000 labelled examples of the judgement | the real work | a model that sounds right |
| 2. **Schema** | input and output types, versioned | an afternoon | uncomparable outputs |
| 3. **Fine-tune** | LoRA/QLoRA on a small base model | an afternoon, one GPU | broad-model drift |
| 4. **Grammar** | constrained decoding to the schema | an afternoon | invalid output, rate ~0 |
| 5. **Eval** | held-out set + a confusion matrix | a day | you cannot say what it is good at |
| 6. **Routing** | when to call it, when to escalate | a day | the orchestrator ignores it |

**Step 1 is the whole project**, and it is why **the corpus is the moat** — the same finding as every other paper in this series. **A specialist without a labelled corpus is a prompt with a name.**

### 8.3 The 2026 state of the art, tiered

| Component | What exists | Tier |
|---|---|---|
| Small capable bases (1–8B class, several families) | open weights, strong instruction-following | A |
| Distillation from frontier models | standard practice, well documented | B |
| LoRA/QLoRA fine-tuning | commodity toolchain | A |
| Grammar-constrained decoding | several libraries, JSON-schema and beyond | A/B |
| Speculative decoding (small draft + big verifier) | in production inference stacks | A |
| Model routing / cascades | productised, rarely measured per task | B |
| Local inference (CPU/Apple/ROCm) | `llama.cpp`, MLX, and the ROCm path | A |
| **Evals for engineering specialists** | **essentially none** | **C** |

**The last row is the hole that matters.** There is no public benchmark for "does this model correctly judge a G-code file, a DFM violation, or a code clause". **Whoever builds one owns the routing table for every engineering agent in 2027.**

---

## 9. The stitch: generalists orchestrate, specialists judge, theory supplies the rules

The architecture this paper argues for, in one table and one sentence.

| Tier | Who | Model size | Its job | Its failure mode |
|---|---|---|---|---|
| **Orchestrator** | the planner | large, general | decompose the intent, dispatch, integrate | confident nonsense at the top |
| **Specialists** | the judges | small, narrow, schema-bound | produce typed judgements on narrow evidence | drift without an eval |
| **Theory** | the rule library | not a model | supply the rules and the matrix (§5–§6) | unexecuted, as today |
| **Gates** | the corpus | not a model | the cost function that decides | too weak, or too slow |
| **Human** | the signer | — | approves, vetoes, owns | the rubber stamp |

**The sentence:** *the generalist is a commodity; the specialist is a judgement; the theory is the rules; the gates are the cost; and the human is the signature.* **Every layer is cheap except the corpus, and the corpus is the only thing that cannot be bought.**

### 9.1 What to measure, in a table that does not exist yet

| Metric | What it tells you | Target shape |
|---|---|---|
| **Specialist accuracy** (per schema) | whether the judge is worth calling | confusion matrix, not a single number |
| **Judge agreement** | whether two specialists disagree, and who is right | disagreements are *findings*, not votes |
| **Escalation rate** | how often the small model defers to the big one | falling over time, without accuracy loss |
| **Cost per build package** | the only honest economics | the number that replaces "tokens" |
| **Mismatch rate** | how often reality disagrees with the recipe | falling per project, per `lib/` change |
| **Valid-IR rate** | whether structured emission works | rising with the grammar, near 100% |

**And the one prohibition that keeps the stitch honest:** *no specialist may be trusted on a schema it was not evaluated on.* A model that judges G-code is not thereby a judge of IFC; **scope is a property of the eval, not of the brand.**

---

## 10. The model ecosystem: what it must become by 2027

| Layer | State in 2026 | What 2027 requires | Who is closing it | Tier |
|---|---|---|---|---|
| **Weights** | open weights from several labs, MoE dominant, sizes from 1B to frontier | *provenance*: which weights, which data, which licence — **and open weights only**, see [the position paper](2027-01-open-weight-position.md) | open-weight labs; licence registries | A/B |
| **Inference** | `llama.cpp` (edge), `vLLM`/`SGLang` (server), `TensorRT-LLM`, `MLX` | one binary that runs a 20B locally and a router that picks it | the inference projects themselves | A |
| **Structured emission** | grammar-constrained decoding, JSON-schema tools, `outlines`-style libraries | **IR emission as a first-class mode**, not a workaround | the structured-output ecosystem | A/B |
| **Tools** | MCP, function calling | standard *capability* servers: geom, mesh, fea, eda, cam | the MCP ecosystem | A/B |
| **Evals** | SWE-bench, terminal-bench, agent benchmarks | **a buildable-deliverable benchmark**: did the thing get made, and to spec | nobody yet — **the hole** | C |
| **Verification** | compiler, tests, model checkers | verifiers as *separate models* with gate authority | the Rust verification stack | B |
| **Cost** | price per million tokens, wildly different | **cost per solved task**, measured on a fixed corpus | his own `cost-per-solved-task.py`; a few others | A |
| **Context** | long context, compaction, retrieval | context *engineering* as a discipline: what to keep, what to summarise, what to drop | harness authors | B |

**The constraint on this table, stated once:** every row is about **open weights**. A closed model is a tier-D comparator on paper and never a component in the loop — not an orchestrator, not a specialist, not a verifier, not a harness. The evidence that this is workable rather than quixotic is in [the open-weight position](2027-01-open-weight-position.md): an open Qwen fine-tune plus a deterministic compiler and an independent verifier solved **155 of 164** held-out SKY130 blocks on consumer GPUs, while the same class of open model still scores roughly **19%** where the frontier scores **70%** on real production boards. **The gap is the work; renting the frontier is not.**

### 10.1 Why structured emission is the hinge

A model that writes prose is a writer. **A model that emits a typed structure under a grammar is a compiler front end.** Three consequences:

1. **The output becomes verifiable** — the schema rejects nonsense before a human reads it.
2. **The output becomes comparable** — two variants are two IRs, not two essays.
3. **The output becomes cheap to route** — a small model can emit IR and a large model can write the rules.

**And the corollary for the model ecosystem:** the interesting 2027 models are not the ones that talk better; they are the ones that **emit a valid IR for a hard schema on the first try**, measured per schema.

### 10.2 The three holes in the model ecosystem, in order of size

| Hole | Why it matters | What closing it looks like |
|---|---|---|
| **No benchmark of buildable deliverables** | agents are graded on code and prose, never on *did a human make the thing* | a corpus of 100 needs → build → mismatch ledgers, scored |
| **No standard needs schema** | every agent invents its own manifest; nothing composes | a small, boring JSON schema for requirements + tests + taboos, with QFD/AD semantics |
| **No gate standard** | DFM rules live in heads and handbooks | a public rule format, versioned, testable, with a reference implementation |
"""

---

## 11. The gap map: twenty holes, who is closing them, and what closure would look like

Each row is a hole in the *stitching*, not in any one product. "Who" is deliberately honest: **where nobody is closing it, the paper says nobody.**

| # | The hole | Who is closing it (or not) | What closure looks like | Tier |
|---|---|---|---|---|
| 1 | **No physical IR** | nobody; CIRCT is the nearest analogue | an MLIR-style dialect set for making things, with lowering | C |
| 2 | **No machine-readable TRIZ** | academics, in papers, not in code | 40 principles as a crate; the matrix as JSON | C |
| 3 | **No needs schema** | QFD tooling, weakly | a small schema with AD independence checks | C |
| 4 | **No gate standard (DFM)** | vendors internally; nobody publicly | open rule format + reference checker | C |
| 5 | **No build-package benchmark** | nobody | 100 scored needs→build cases | C |
| 6 | **Geometry verification** | Rust tooling (Kani/Verus) is ready, unused here | property-tested kernels; proved mass properties | B |
| 7 | **Model→IR emission** | structured-output ecosystem | valid-IR-on-first-try, measured per schema | B |
| 8 | **Agent collision in parallel work** | worktrees + harnesses, ad hoc | variant=branch=worktree=workspace as a convention | A |
| 9 | **Cost attribution per task** | a few practitioners | cost per solved task on a frozen corpus | A |
| 10 | **Provenance of artefacts** | supply-chain tooling (sigstore-style) | signed manifests per build package | B |
| 11 | **Interchange fidelity** | OCCT, STEPcode, KiCad | round-trip conformance suites in CI | A |
| 12 | **Human-backend instruction format** | nobody formally | a procedure schema with mandatory checks | C |
| 13 | **Mismatch ledger** | nobody | a format, plus ten public examples | C |
| 14 | **Eval of "did it get built"** | nobody | photographic + measured acceptance evidence | C |
| 15 | **Design-theory integration in agents** | almost nobody; a few TRIZ+LLM papers | TRIZ rules callable as tools by an agent | C |
| 16 | **Open PDK/process data for making** | open silicon has it; mechanical does not | open material/process databases with gates | C |
| 17 | **Local model for gate checking** | inference stacks make it possible | a 7B model that reads a gate report and explains it | B |
| 18 | **Verifier authority in agent teams** | harness design, ad hoc | builder/verifier separation as a protocol | B |
| 19 | **Durable long-horizon project state** | git + files, ad hoc | a project state file + stage gates | B |
| 20 | **The stitching itself** | **nobody, and that is the opportunity** | one reference architecture, five layers, end to end | C |

**Read the tiers down the right column:** three A, five B, twelve C. **That distribution *is* the finding**: the components exist, and the *stitching* does not. **2027 is a stitching year, not an invention year**, and the people who win it will be the ones who assemble rather than the ones who rebuild.

### 11.1 Three rules for choosing which hole to work on

| Rule | What it filters | The test |
|---|---|---|
| **Work the hole that is a *format*, not a *feature*.** | formats compose; features compete | if closing it helps someone else's product, it is a format |
| **Work the hole where a paper artefact already exists but is not executable.** | TRIZ, QFD, axiomatic design, DFM handbooks | the knowledge is older than the software, and that is the opportunity |
| **Work the hole whose closure is measurable in one quarter.** | a JSON schema, a crate, a 100-case corpus | if it cannot be shown by March, it is a research program, not a hole |

**What that leaves, in order:** the TRIZ matrix (a table), the needs schema (a schema), the gate format (a spec), the mismatch ledger (a file format), and the build-package benchmark (a corpus). **Five artefacts, all of them boring, all of them stitches.**

---

## 12. Where meaningful progress is actually happening

Ranked by **structural leverage** — how much else it makes possible — not by press coverage.

| Rank | The progress | Why it is structural | Tier |
|---|---|---|---|
| 1 | **MLIR's existence** | it proved IR pluralism as an architecture, and everything in layer 3 can copy it | A |
| 2 | **CIRCT** | hardware already has an MLIR dialect stack; it is the template for a physical one | A |
| 3 | **Halide's algorithm/schedule split** | the conceptual key to separating *what* from *how* | A |
| 4 | **The Rust verification stack** | makes agent-written code *checkable*, which is the trust problem | B |
| 5 | **Structured decoding** | turns a model into a compiler front end | A/B |
| 6 | **MCP** | the first standard way to give an agent a capability | A/B |
| 7 | **`git worktree` + `jj`** | cheap, correct parallel interpretation | A |
| 8 | **llama.cpp / vLLM / MLX** | local and cheap inference makes verification loops affordable | A |
| 9 | **Open silicon (Yosys→OpenROAD→Tiny Tapeout)** | the only complete open manufacturing ladder, and a working example of gates | A |
| 10 | **WikiHouse-style build packages** | a house as a cut list: proof that the artifact can be instructions | B |
| 11 | **E-graph rewriting (egg)** | the mechanism for principled variant generation | B |
| 12 | **Cost-per-solved-task discipline** | the only metric that resists vendor marketing | A |
| 13 | **TRIZ + LLM papers** | early, but they show the rules can be prompted | C |
| 14 | **Axiomatic Design tooling** | small, academic, but the right formalism for gates | C |

**The uncomfortable ranking:** the top three are all *compiler* ideas from before 2010 (§3, §4), and the bottom four are the ones with 2026 papers. **The progress that matters is old and structural; the novelty is mostly in the wrapper.**

---

## 13. The 2027 reference architecture

```
        human vision (words, gestures, a sketch on a napkin)
                              │
              ┌───────────────▼────────────────┐
   layer 1    │  INTENT: the ten questions      │   agent + QFD weights + taboos
              └───────────────┬────────────────┘
                              │  needs.toml (schema) + acceptance tests
              ┌───────────────▼────────────────┐
   layer 2    │  SPEC: FRs × DPs, AD checks     │   independence + information axioms
              └───────────────┬────────────────┘
                              │  recipe IR (dialects: mech/sheet/print/pcb/build/plant)
              ┌───────────────▼────────────────┐
   layer 3    │  RECIPE: process-neutral program│   e-graph + TRIZ rewrite rules
              └───────────────┬────────────────┘   variant search to a cost bound
                              │  N variants, each justified by a principle
              ┌───────────────▼────────────────┐
   layer 4    │  BACKENDS: machine | cutlist |  │   MLIR-style lowering per dialect
              │  procedure | bill | test        │
              └───────────────┬────────────────┘
                              │  build package (signed manifest)
              ┌───────────────▼────────────────┐
   layer 5    │  VERIFY: gates + acceptance     │   property tests, Kani/Verus, checks
              └───────────────┬────────────────┘
                              │  mismatch ledger
                              ▼
                     the built thing, and a
                  better library for next time
```

| Component | The build choice | Why this one |
|---|---|---|
| **Intent** | a schema + ten questions, not a chat | repeatability beats fluency |
| **Spec** | QFD weights + Axiomatic independence checks | two mature formalisms, both trivially computable |
| **Recipe IR** | typed, dialect-based, e-graph-backed | MLIR's lesson, CIRCT's proof |
| **Variant search** | TRIZ rules + gate cost | principled, not random |
| **Backends** | one per process, lowering from the IR | the only way to avoid silos |
| **Verify** | gates as code, checks in every step | trust is the product |
| **State** | files in git, one project.toml | no database, no lock-in |
| **Parallelism** | branch = interpretation, worktree = agent | cheap and correct |

### 13.1 How the five layers map onto the rest of this series

The papers already written in this repo are not a different project; they are **the same five layers, applied to a body instead of a bench.**

| Layer | In the training papers | In the geometry papers | In this paper |
|---|---|---|---|
| **1. Intent** | "I want to be able to get up off the floor at 78" | "I want a bench that husks hazelnuts" | the ten questions |
| **2. Spec** | eight channels, six numbers, gates | needs.toml + acceptance tests | QFD weights + AD independence |
| **3. Recipe IR** | the six-day week: drills, sets, rounds | the process-neutral recipe | the physical IR (the hole) |
| **4. Backends** | a body, a bag, a mat, a bed | machine, cut list, procedure, bill, test | lowering tables |
| **5. Verify** | the calibration set and the governor | gate tables and mismatch ledgers | property tests, Kani/Verus, signed manifests |
| **Parallelism** | six days, one body, one week | three variants, three branches | branch = interpretation |

**The unification, stated once:** *every paper in this series is a compiler from an intention to an executable instruction set, with gates, a cost function, and a mismatch ledger — the only things that change are the backends.* **A body is a backend. A CNC is a backend. A pair of hands is a backend. A hedge is a backend.** That is why the same eight verbs — `cut, join, form, place, finish, plant, seam, test` — read correctly in all three domains.

**And the corollary for the roadmap:** anything built for the bench (the gate runner, the variant search, the build package format) is **immediately reusable for the training papers**, because the layers are the same. **Build once at layer 3, use everywhere at layer 4.**

---

## 14. Three research programs worth a year each

| Program | The question | The artifact | Why it is a year, not a decade |
|---|---|---|---|
| **P1. TRIZ as a rewrite library** | can the 40 principles generate variants that gates then rank? | `triz` crate + 1,521-cell matrix JSON + three worked builds | small, bounded, testable |
| **P2. A physical IR with dialects** | can six dialects lower to five backends from one recipe? | an MLIR-style dialect set (or a plain Rust IR), with lowering tables | CIRCT proves the pattern |
| **P3. The build-package benchmark** | can 100 needs→build cases be scored on whether a human made the thing? | 100 cases + a scoring rubric + public mismatch ledgers | it is a corpus, not a discovery |

**The order:** P1 first, because it is the cheapest and it produces the *rules* the other two need. **P2 second**, because an IR with no rules is a format. **P3 last**, because a benchmark of unprincipled variants measures nothing.

### 14.1 What each program would falsify

| Program | The claim it tests | If it fails |
|---|---|---|
| **P1** | TRIZ is a usable rewrite system | variant generation stays a prompt trick, and the design-theory layer is decoration |
| **P2** | one IR can serve machine, cut list, procedure and plant | the domain is irreducibly plural, and stitching must be per-process |
| **P3** | "did it get built" can be scored | agents will keep being graded on prose, and the trust problem stays unsolved |

---

## 15. How to verify this paper in a day

| Hour | Task | What it settles |
|---|---|---|
| 1 | Read MLIR's docs on dialects and progressive lowering; skim CIRCT's structure | that the pattern is real and copyable |
| 2 | Read Halide's algorithm/schedule tutorial | that the split is the key idea |
| 3 | Build `egg`'s tutorial; write one rewrite rule for a trivial IR | that e-graph rewriting is an afternoon, not a thesis |
| 4 | Find the 40 principles and the contradiction matrix; try to encode three of them | **that the rules are encodable, and that nobody has** |
| 5 | Read Modular's docs for what is open and what is not | the licence boundary, on that day |
| 6 | Run one structured-output grammar that emits a small schema | that models can be compiler front ends |
| 7 | Read Axiomatic Design's two axioms and QFD's matrix; sketch your own needs schema | that the spec layer is manual, not magical |
| 8 | Read one Tiny Tapeout flow and its gates | that a complete open ladder exists in one domain |

**After eight hours you will be able to contradict this paper with evidence**, which is the only relationship worth having with a document like it.

### 15.1 What 2027 looks like if the stitching works

| Quarter | The observable | Who notices |
|---|---|---|
| **Q1** | a public JSON of the 40 principles and the contradiction matrix; two agents that generate variants from it | designers who use TRIZ by hand |
| **Q2** | a needs schema and a gate format, adopted by three projects that do not share a vendor | anyone integrating agents into making |
| **Q3** | a recipe IR lowering to two backends (a machine program and a prose procedure) | the first "one recipe, two outputs" demo |
| **Q4** | a 100-case build-package corpus with scored mismatch ledgers | everyone who wants to prove an agent is useful |
| **Year end** | **one chain that goes from a sentence to a cut list to a built object, in public** | the thing this paper is actually about |

**What does *not* happen in 2027, stated to keep the map honest:** no universal CAD successor, no kernel that replaces OCCT, no model that designs a house unaided, and no standard that everyone adopts. **The year is a stitching year: the components already exist, the chain does not.**

---

## 16. What would falsify the thesis

| The claim | The falsifier | What it would mean |
|---|---|---|
| **The IR is the centre** | a company dominates by owning a format, not an IR | the strategy becomes licensing, not architecture |
| **TRIZ is encodable and useful** | 40 rules produce variants the gates always reject | the design-theory layer is a ritual |
| **Structured emission is the hinge** | models that emit prose plus a checker outperform IR emitters | the compiler analogy is decorative |
| **Stitching is the opportunity** | a vertically integrated vendor ships the whole chain | the opportunity closes before it opens |
| **Build packages are the deliverable** | humans ignore procedures and read models anyway | CADthink wins by habit, not by argument |

**The paper's own standing test:** *if in twelve months no one has published a machine-readable TRIZ matrix, an IR that lowers to two backends, or a scored build-package corpus, then this is a map of a country that does not exist* — and it should be kept only as a list of what to build.

---

## 17. Conclusion

**The software ecosystem is mature in the wrong places and absent in the right one.** It can compile code to any machine on earth and verify the result; it cannot compile an intention into a thing a human can build, because it has never had a *physical IR*.

**The model ecosystem is converging on the one capability that matters here:** *emitting a typed structure under a grammar.* That is a compiler front end, and it makes everything else ordinary.

**The design-theory layer — TRIZ, Axiomatic Design, QFD, C-K — is the missing content**, and it is missing for an absurd reason: **it was never written down in a form a machine can execute.** Forty principles, one 1,521-cell matrix, one Ideal Final Result. **That is a JSON file and a crate**, and in 2027 it is the difference between variants that are *generated* and variants that are *guessed*.

**And the stitching is the opportunity.** Twelve of the twenty holes in §11 are unowned. The components exist — MLIR, CIRCT, Halide, the Rust verifier, MCP, worktrees, open silicon — and **nobody has assembled them into a chain that ends in a buildable thing.** The people who win 2027 will not be the ones who write the best model or the best kernel. They will be the ones who **stitch a compiler chain from a sentence to a cut list, and prove it by building something.**

**Soli Deo gloria.**
