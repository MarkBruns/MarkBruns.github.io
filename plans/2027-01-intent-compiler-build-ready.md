# The Intent Compiler

**From a vision in words to a thing that can be built — by a machine, a cutter, a planter, or a pair of hands. What the agent must produce, and what it must say, for a human to realise what he meant**

**Mark Bruns · 2026-12-11 · a paradigm paper. Not a CAD paper.**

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

**And the plan is already scheduled to be wrong.** What you are reading is revision 0 — the origin, and the only version that has not yet been tested. **Revision one lands on 18 December, revision two on 25 December, revision three on 31 December** — one per week, each a real revision, not a proofread. On 1 January 2027 we start work with a fourth version in hand and the first three in the bin. **A plan that cannot survive its own December is not a plan; it is a mood with deadlines.**

**Read on if** you have ever handed someone a drawing and watched them build the wrong thing — or if you have ever wanted something made and been told to learn a package first. Ten thousand words is a fair price for the end of that.


## 0. What this paper refuses

OpenCascade's goal was **a free CAD package**. Free as in licence, free as in "you do not pay Dassault". It succeeded, and in succeeding it reproduced the thing it opposed: **the model is the artifact, and the model is constrained by what the kernel can represent.**

This paper refuses that outcome at the root. **The artifact is not a model. The artifact is a build package: the instructions that make the thing exist, plus the evidence that the instructions will work.** A model may be an intermediate product. It is never the deliverable.

| The old chain | The chain this paper proposes |
|---|---|
| vision → sketch → CAD model → drawing → someone re-reads it → machine file | **vision → needs → acceptance tests → recipe → build package → build → mismatch report → better recipe** |
| the expert is the one who can drive the package | the expert is the one who can state what he wants and check what he got |
| the package's features bound the design | the process's gates bound the design, and the package is replaceable |
| the output is geometry | the output is **a machine program, a cut list, a procedure, a material order, and a test** |

**The one-sentence thesis:** *the agent's job is not to model the thing; it is to compile an intention into instructions, and to prove the instructions before anyone cuts, prints, welds, plants, or mixes.*

---

## 1. CADthink, named so it can be refused

"CADthink" is a set of assumptions so deep that most people never see them as choices. Each one is a constraint on the vision, and each one has a replacement.

| The assumption | What it costs | The replacement |
|---|---|---|
| **The model is the truth** | the thing becomes whatever the model can represent | **the acceptance test is the truth**; models are substrates |
| **Geometry first, process later** | DFM is a review meeting at the end | **the process is a parameter from the first sentence** |
| **One canonical solid** | mesh, drawing, cut list and G-code drift apart | **one recipe, many representations, all generated** |
| **Parametric history** | the model is a stack of operations the package can express | **a recipe with named decisions**, so any backend can re-derive |
| **Drawing as the human interface** | the artisan must be a drawing reader | **procedure as the human interface**, with drawing as an optional view |
| **Precision as the default** | tolerance invented where it does not matter, absent where it does | **tolerance declared per feature, from the process** |
| **Scale is continuous** | a house and a bracket share a data path and neither is served | **scale-specific backends**, same recipe language |
| **The human is the operator of the model** | the human is downstream and late | **the human is a backend, with capabilities and an error model** (§5) |
| **The package is the product** | licence, version lock-in, training | **the compiled instructions and the process library are the product** |

**The test for whether a design process is CADthink-poisoned:** *can you hand the output to a person who has never seen the software, and can that person build the thing without asking a question?* **If not, the output is a model, not instructions.**

---

## 2. The five kinds of output (the artifact algebra)

Every buildable thing, from a bird feeder to a house to a steel heron, decomposes into five output kinds. **A build package is complete when all five exist or are explicitly declared unnecessary.**

| Kind | What it is | For whom | Example | The gate it needs |
|---|---|---|---|---|
| **1. Machine program** | instructions a machine executes | printer, CNC, laser, plotter, embroidery, robot arm | G-code, DXF toolpath, Gerber, print file | it loads, it runs, it produces the geometry |
| **2. Cut list / part set** | every piece, with dimensions, material, grain, quantity | the person at the saw, or the panel optimiser | `cutlist.csv`, panel nesting, plywood yield | sums to the design; sheet yield ≥ threshold |
| **3. Procedure** | ordered human steps, with checks at each step | the artisan, the owner, the apprentice | text, photos, a video, a checklist | a person who has not seen the design can follow it |
| **4. Material order / bill** | what must be bought, in what quantity, what substitutes | the buyer, the budget | takeoff, planting schedule, hardware list | prices, availability, substitutes |
| **5. Acceptance test** | how the human knows the step or the thing is right | everyone | "the panel sits flush within 1 mm; photograph it" | it can fail, and the failure is visible |

**The algebra, in one line:** *machine program + cut list + procedure + bill + test = build-ready.* **Miss any one and the vision dies at a different point** — at the machine, at the saw, at the instruction, at the budget, or at the moment nobody checks and the error compounds.

**And the important asymmetry:** a **model** can be complete and build-unready; a **build package** cannot. That is why the model cannot be the deliverable.

---

## 3. The seven objects the agent must produce and communicate

This is the answer to "what do agents need to communicate with humans". **Seven objects, each with a purpose, a format, and a failure it prevents.**

| # | Object | What it is | Format | Failure it prevents |
|---|---|---|---|---|
| **1** | **Needs manifest** | what the thing must do, for whom, in what conditions, with what acceptance tests | `needs.toml`, one page | building the wrong thing beautifully |
| **2** | **Unknowns register** | every assumption the agent had to make, marked, with the cheapest way to resolve it | table, in the repo | silent invention of the client's requirements |
| **3** | **Decision ledger** | every decision taken, by whom, on what evidence, reversible or not | append-only `decisions.md` | arguments that recur because nobody recorded the last one |
| **4** | **Variants** | three candidate interpretations, each buildable, each with a gate table | branches + cards | premature convergence on the first idea |
| **5** | **Build package** | the five output kinds, signed and dated | `out/<variant>/` | a design that cannot be executed |
| **6** | **Mismatch ledger** | where reality diverged from the recipe, in mm, minutes and dollars | table, from the build | the same error every time, because nobody wrote it down |
| **7** | **Process library** | the reusable code the agent wrote this time, so next time is cheaper | `lib/process/` | starting from zero on every project |

**The rule that makes the seven work:** *nothing is communicated as prose alone.* Every object is a **file**, every file has a **schema**, and every schema has a **gate**. **A conversation that is not written down is a conversation that has to be repeated** — and repetition is how a project becomes a conversation instead of a thing.

### 3.1 The needs manifest, and why it is the hard part

```toml
# needs.toml — v3, agreed 2026-12-11
[subject]
name = "hazelnut husking bench"
for  = "one man, 67, 4 hours/week, in a cold shed with no power"
why  = "husk 20 kg of hazelnuts in an afternoon without kneeling on concrete"

[requirements]
R1 = "husks 20 kg in <= 4 h with one operator"
R2 = "operator never kneels; working height 950-1050 mm"
R3 = "no power tools; hand tools and a drill only"
R4 = "built from scrap <= 1 sheet of 18 mm ply + 20 m of 45x70"
R5 = "disassembles to two pieces that fit in a car"
R6 = "cost <= $120"

[acceptance]                       # the tests, not the hopes
A1 = "20 kg batch husked in <= 4 h, timed, one afternoon"
A2 = "operator can build and use it while standing"
A3 = "two pieces, each <= 1200 mm, carried by one person"
A4 = "receipts <= $120"
A5 = "survives a 90 kg static load on the drum platform"

[unknowns]
U1 = "husking mechanism: abrasive drum vs hand-crank roller"   # resolve by: 1 h trial
U2 = "does the scrap include a 1200 mm offcut?"                # resolve by: measure
U3 = "is a foot-operated lever worth the extra build time?"     # resolve by: variant v2
```

**Why this is the hard part:** a client does not know what he knows. He says "a husking bench" and the requirements are *implicit in his body, his shed, his scrap pile and his patience.* **The agent's first job is elicitation, not design**, and the manifest is the elicitation made visible.

### 3.2 The unknowns register: the anti-hallucination device

| Unknown | Why it matters | Cheapest resolution | Cost | Blocking? |
|---|---|---|---|---|
| Abrasive drum vs roller | changes the whole machine | one hour with a bucket, sandpaper and a crank | $5 | yes |
| Available scrap offcut | may make the design impossible | measure the pile | 5 min | yes |
| Foot lever worth it | affects build time by 3 h | build variant v2 later | — | no |

**The register is the difference between an agent that invents and an agent that asks.** Its format is a table, its rule is *every assumption appears here before it appears in a recipe*, and its gate is: **a recipe may not depend on a blocking unknown.**

### 3.3 The decision ledger: append-only, and it is the memory

| # | Decision | By | Evidence | Reversible? | Date |
|---|---|---|---|---|---|
| D1 | Stand-up bench, not sit-down | client | R2, and a 67-year-old's knees | no | 12-11 |
| D2 | Abrasive drum | trial, 1 h | A1 met in the trial at 4.8 kg/h | yes | 12-11 |
| D3 | 18 mm ply gussets, not 45×70 bracing | agent | scrap inventory U2 | yes | 12-12 |
| D4 | Two-piece knock-down | client | R5 | no | 12-12 |

**The ledger is what stops the same argument happening three times**, and it is the artifact that makes a project legible to the next agent, the next human, and the man himself in March when he has forgotten why the drum is angled at 12°.

### 3.4 The build package: the tree, and what goes in each leaf

```
out/husking-bench/v3/
  machine/
    cnc/panel-nesting.dxf          # if a CNC shop cuts the panels
    drill/drill-template.pdf       # 1:1 paper template for hand drilling
  cutlist/
    cutlist.csv                    # part, qty, material, L, W, T, grain
    sheet-plan.svg                 # nesting with yield %
  procedure/
    build.md                       # 24 steps, each with a check
    photos/step-04.jpg             # optional
  bill/
    materials.csv  hardware.csv
  test/
    acceptance.md                  # A1-A5, how to measure each
  manifest.json                    # hashes, commit, toolchain, date
```

**Note what is absent: a CAD model.** Not because geometry is unnecessary, but because **geometry is a means to the five kinds of output**, and shipping it invites the reader to treat it as the deliverable.

---

## 4. The conversation protocol: what the agent must ask, and in what order

An agent that starts designing has already failed. **The order is: purpose, body, place, material, time, money, skill, failure — then design.**

| # | Question | Why it must come first | What it produces |
|---|---|---|---|
| 1 | **What is the thing for, in one sentence, in your words?** | a vision is not a specification | the purpose line |
| 2 | **Who uses it, with what body, for how long, and in what posture?** | most designs die at the body, not the geometry | R2-style constraints |
| 3 | **Where does it live — weather, floor, power, light, space?** | the site is a parameter, not a setting | environment block |
| 4 | **What is already in the shed?** | the material is often predetermined by the scrap | material inventory |
| 5 | **How much time do you have to build it, and to use it?** | build time is a design constraint, not a project cost | time budget |
| 6 | **What is the money ceiling, and what would you trade to keep it?** | trade-offs must be stated, not inferred | cost vector |
| 7 | **What is your skill, and whose hands will actually do this?** | the human backend has a skill parameter (§5) | instruction granularity |
| 8 | **What must never happen?** | the safety and dignity constraints | prohibitions |
| 9 | **How will you know it worked?** | the acceptance test is the design | A1–A5 |
| 10 | **What would make you reject it after a month?** | longevity is a requirement, not a hope | the abandon criterion |

**Then, and only then, three variants** — never one. **A single proposal is a decision the agent made on the client's behalf**, and the client's authority is exactly the choosing.

**Three variants, always, and they must differ in kind, not in degree:**

| Variant | What it changes | Why it is included |
|---|---|---|
| **A. The obvious one** | the straightforward build | it is probably right, and it must be on the table |
| **B. The cheap one** | fewer parts, less material, more labour | it exposes what the client values |
| **C. The strange one** | a different mechanism, or a different process entirely | it is where the vision gets *shaped* rather than *satisfied* |

### 4.1 The four registers of a vision

A client does not speak in requirements; he speaks in four registers, and the agent must hear all four.

| Register | What it sounds like | What it actually contains | The agent's move |
|---|---|---|---|
| **Object** | "a bench", "a heron", "a bed of berries" | the noun, and the category | ask for the verb |
| **Verb** | "husks", "stands", "doesn't blow over" | the function, and the acceptance test's seed | write the acceptance test *here* |
| **Constraint** | "out of the scrap", "no power tools", "$120" | the material, the process and the money | turn each into a parameter |
| **Taboo** | "I'm not kneeling", "nothing that can rust", "nothing I have to paint" | the prohibition, which is a requirement in disguise | **the taboos are the design** |

**The finding that matters:** *the taboos carry more design information than the object does.* "I'm not kneeling" determines the working height, the machine type, the build sequence and the cost — and no CAD package has a field for it. **The agent's first job is to collect taboos**, because a design that violates one is rejected regardless of how well it satisfies the rest.

**And the ambiguity to expect:** the client says "simple" when he means *few parts* one day and *few operations* the next. The manifest must say which, and the decision ledger must record the choice, or the third variant will be rejected for a reason that was already settled in week one.

---

## 5. The human as a backend

This is the deepest break with CADthink, and the most useful. **A pair of hands is a machine with a capability envelope, an error model, and a cost per unit of work.** Treat it like one, and instructions become compilable.

### 5.1 The human capability envelope

| Parameter | What it changes | How to express it in the recipe |
|---|---|---|
| **Posture and height** | whether the work happens at all | working plane, reach envelope, "never kneel" |
| **Sustained force** | hand tools vs power tools | max torque, max repetition, rest intervals |
| **Precision** | tolerance declared per feature | "±2 mm with a jig, ±8 mm freehand" |
| **Skill** | instruction granularity | novice: every step + check; expert: intent + critical dims |
| **Patience** | step length and count | "no step longer than 20 minutes" |
| **Visibility** | marking, jigs, 1:1 templates | templates at 1:1 as a backend feature |
| **Failure mode** | what the human does when unsure | "if X, stop and photograph" |

### 5.2 The instruction as compiled output

| The agent says | The human needs | The compiled form |
|---|---|---|
| "attach the gusset" | where, which face, which fasteners, what tolerance | step + diagram + check |
| "make it flush" | how flush, measured how | "within 1 mm, checked with a straightedge and light gap" |
| "cut to length" | which length, which end, which reference | "1180 mm from the squared end, mark, cut, re-measure" |
| "it should be strong" | how strong, tested how | "90 kg static, no deflection over 3 mm" |

**The gate on a procedure: a person who has not seen the design must be able to follow it, and every step must have a check that can fail.** A step without a check is an instruction to hope.

### 5.3 The error budget, which replaces "precision"

| Source | Typical | Mitigation in the package |
|---|---|---|
| Marking | ±1–3 mm | 1:1 template, story stick |
| Sawing | ±1–2 mm | stop block, jig |
| Assembly | ±2–5 mm cumulative | sequence, dry fit, adjustable joint |
| Material | ±1 mm, plus warp | grain direction, flatten first |
| Machine | ±0.1 mm | irrelevant unless the human is the bottleneck |

**The design rule that follows:** *tolerances are declared per feature from the process, not inherited from the model.* **And the acceptance test must be looser than the error budget, or it is a test of luck.**

---

## 6. Inside the compiler

```
needs.toml
   │  (elicitation, §4)
   ▼
spec: requirements + acceptance tests + unknowns  ──►  gate: no blocking unknown
   │
   ▼
recipe IR: process-neutral steps (join, cut, form, place, plant)
   │        + decisions + tolerances + material refs
   ▼
three variants ──►  gate table (mass, cost, time, risk, DFM)
   │
   ▼
backends ──►  machine program  │  cut list  │  procedure  │  bill  │  tests
   │
   ▼
build package (signed) ──► build ──► mismatch ledger ──► library
```

**The key architectural choice:** the IR is **process-neutral and named**, not geometric. A step says *"join panel A to panel B along edge 1, with 4 screws, tolerance ±1.5 mm"* — and **each backend decides what that means**: a CNC program, a drawing, a sentence, or a planted hedge.

### 6.1 Process-neutral primitives (the vocabulary)

| Primitive | Meaning | Backends that can execute it |
|---|---|---|
| `cut(part, dims, from)` | reduce material to a part | panel saw, CNC, hand saw, laser |
| `join(a, b, method, tol)` | fasten two parts | screws, glue, weld, mortise, zip tie, earth |
| `form(part, shape)` | bend, fold, steam, kerf | press brake, jig, hand, heat |
| `place(obj, location, ref)` | put it somewhere | layout line, GPS, stake, jig |
| `finish(surface, kind)` | sand, oil, paint, wax | hand, spray, brush |
| `plant(species, location, guild)` | living material | a person with a spade |
| `seam(a, b)` | make a joint invisible or watertight | welder, caulk, felt, soil |
| `test(thing, how)` | verify | a person with a tape and a camera |

**Eight primitives cover houses, benches, sculptures and beds.** The list is deliberately small because **the compiler's job is to be learnable by both the agent and the human**, and a vocabulary of eight can be taught in an afternoon.

### 6.2 Why the agent must write its own library

The instruction was: *the agent develops reusable code for its own purposes, which serve the needs of the process.* That is exactly right, and it has a name: **the process library is the compounding asset.**

| Layer | What the agent writes | Why it is the agent's, not the vendor's |
|---|---|---|
| **`lib/process/`** | primitives (the eight), with tests | they encode *this* workshop's reality |
| **`lib/backends/`** | compilers from IR to G-code, cut list, prose | every shop has different machines and hands |
| **`lib/gates/`** | DFM and buildability rules | the rules are the moat; nobody publishes them |
| **`lib/corpus/`** | past builds, with mismatch ledgers | the only dataset that describes *your* errors |
| **`lib/prose/`** | templates for procedures, bills, tests | the human interface, versioned |

**The test of whether the library is real:** *the second project of the same kind takes half the time, and the improvement is traceable to a file in `lib/`.* **If not, the agent wrote a one-off, and the compounding did not happen.**

### 6.3 The agent's DSL: written by the agent, for the process

The instruction was that the agent should **develop reusable code for its own purposes, serving the needs of the process** — not code that imitates a CAD API. That means the agent writes a small language, and the language is a *process* language.

| It is not | It is |
|---|---|
| `create_box(w, h, d)` | `cut(part, from, dims)` |
| `boolean_cut(a, b)` | `form(part, "curved", jig)` |
| `fillet(edge, r)` | `join(a, b, method, tol)` |
| a geometry API | a **workshop vocabulary** |

**Why the agent should own it, in three arguments:**

1. **The vocabulary is empirical.** The right primitives are the ones that appear in *your* builds, and only the mismatches reveal them. A vendor's API is a guess about everyone; the library is a measurement of you.
2. **It must be teachable to a human.** Eight verbs an apprentice can learn in an afternoon are better than four hundred functions and a manual. **The DSL is also the curriculum.**
3. **It is the thing that compounds.** Geometry is commodity; *the worked-out process vocabulary of one shop* is not.

**How it evolves, honestly:** every mismatch ledger entry proposes **exactly one of four changes** — a new primitive, a changed default, a new gate, or a new backend. Nothing else is allowed, because a library that grows in other ways grows into a framework, and frameworks are what this paper is trying to escape.

| Mismatch | Change type | The edit |
|---|---|---|
| stop-block dims 3 mm short | **changed default** | `cut` adds kerf allowance |
| ply spring-back | **changed default** | former radius parameter |
| axle friction | **new part** | bushing in the bill |
| step 12 too long | **new gate** | procedure gate: no step > 20 min |

**The line that keeps the language honest:** *the agent may add a verb only when three separate builds needed it.* One build is a workaround; three is a primitive.
"""

---

## 7. What pi and herdr are actually for

Not a CAD application. **A project state machine with several views.**

| Layer | The tool | Its role in the intent compiler |
|---|---|---|
| **The model / agent** | pi | **the interviewer, the compiler writer, and the verifier.** Three roles, three modes of work |
| **The multiplexer** | herdr | **one pane per conversation partner**: the client, the compiler, the backend, the build |
| **The source control** | git worktrees | **one branch per interpretation** (§7.2) |
| **The state** | a plain directory | `needs.toml`, `decisions.md`, `unknowns.md`, `lib/`, `out/` — **no database** |
| **The gate** | a CLI | `bpg gate` returns JSON; the pane shows it; the human reads one line |

**And the weights are open.** Every role in that table is played by an open-weight model through OpenRouter — the interviewer, the compiler writer and the verifier alike. A closed model is a tier-D comparator on paper and never a seat in the topology: see [the open-weight position](2027-01-open-weight-position.md).

### 7.1 Four panes, four conversations

| Pane | Who is talking | What happens there | What must be visible |
|---|---|---|---|
| **1. Intent** | client ↔ agent | the ten questions, the manifest, the variants | the manifest, always |
| **2. Compiler** | agent ↔ agent | writing the recipe, the backends, the gates | the gate table |
| **3. Backend** | agent ↔ machine/artisan | compiling to G-code, cut list, procedure | the artifact diff |
| **4. Build log** | human ↔ reality | the mismatch ledger, photographs, measurements | the last build, not the plan |

**The design insight:** *the four panes are four different kinds of conversation, and collapsing them is what makes design tools feel like forms.* A CAD package has one pane — the model — and therefore one conversation, which is why the client's voice disappears at the first click.

### 7.2 Branch per interpretation, not per file

| Branch | What lives there |
|---|---|
| `intent/main` | the manifest, the ledger, the chosen variant pointer |
| `v1-drum/` | an interpretation, complete with its build package |
| `v2-roller/` | another, differing in *kind* |
| `v3-stomp-lever/` | the strange one |
| `library/` | the process primitives and gates, merged on their own schedule |

**`intent/main` never contains a model.** It contains **the decision**: which variant is chosen, on what evidence, and where its package is. **The repo's history is the project's thinking**, and that is the thing worth versioning.

### 7.3 The state file that keeps an agent honest

```toml
# project.toml — the whole state, in one file, readable by an agent in one look
[project]
name = "husking-bench"
stage = "variants"          # elicit | spec | variants | compile | build | mismatch
chosen = ""                 # empty until a variant wins

[unknowns]
blocking = 1                # may not advance while > 0
open = 3

[gates]
last_run = "2026-12-12T02:41"
passing = 4
failing = ["buildability:step-07-lacks-a-check"]

[build]
started = ""
mismatches = 0
```

**The rule:** *the agent may not advance the stage while a blocking unknown is open.* That single line is the difference between an assistant and a confident fabricator.

---

## 8. One project, three backends: a worked example

**The vision, in the client's words:** *"I want a bench out of the scrap plywood that husks hazelnuts while I stand, and I want to build it in an afternoon."*

**The manifest** is §3.1. **The variants** are three. Take `v1-drum` and show the four backends, because the same recipe must serve all of them.

### 8.1 The recipe (process-neutral, ~30 lines)

```toml
[part.frame]
cut(legs, 4, from="45x70", len=900)
cut(rails, 4, from="45x70", len=1100)
join(legs, rails, method="screw+glue", tol=1.5)
form(brace, "diagonal", jig="1:1-template")

[part.drum]
cut(drum_body, 1, from="18mm ply", 320x480)
form(drum_body, "curved", jig="former-3")
join(drum_body, axle, method="bolt", tol=1.0)
place(drum, frame.top, ref="centre-line", height=980)

[part.drive]
join(crank, axle, method="bolt")
test(crank, "turns freely, <= 5 N at the handle")
```

### 8.2 The four compiled outputs

| Backend | The output | What the human receives | The gate |
|---|---|---|---|
| **CNC shop** | `panel-nesting.dxf` + `cutlist.csv` | a nested sheet plan at 92% yield, and a pick-up list | parts fit the sheet, tabs for the drum curve |
| **Hand tools** | `cutlist.csv` + `1:1-templates.pdf` | a story stick and a paper template for the curve | template matches the recipe within 1 mm |
| **Procedure** | `build.md`, 22 steps | "Step 7: clamp the former to the drum blank. Check: the gap at each end is under 2 mm. If not, stop." | a novice can follow it; every step has a check |
| **Bill** | `materials.csv` | ply 1 sheet, 45×70 12 m, 40 screws, 1 axle, glue | totals ≤ $120; substitutes listed |
| **Test** | `acceptance.md` | A1–A5 with how to measure each | each can fail visibly |

**And the fifth output is the one CAD never produces:** `test/acceptance.md` tells the man how to *know*, which is the difference between a plan and a practice.

### 8.3 The build, and the mismatch ledger

| Step | Planned | Actual | Delta | Cause | Fix in the library |
|---|---|---|---|---|---|
| leg length | 900 | 897 | −3 | saw kerf + stop drift | **add 3 mm to all stop-block dims** |
| drum curve | former-3 | sprung 4 mm at ends | +4 | ply spring-back | **former radius −2 mm for 18 mm ply** |
| crank force | ≤5 N | 7 N | +2 | axle friction | **add bushing to the BOM** |
| build time | 4 h | 5 h 40 | +1:40 | step 12 took 40 min | **split step 12 into two with a check** |

**Four mismatches, four library changes.** That table is the compounding, and it is the reason the second bench takes three hours.

---

## 9. The mismatch loop: why this is the only part that compounds

| Loop stage | What happens | The artifact | The asset |
|---|---|---|---|
| **Plan** | needs → recipe | `needs.toml`, `recipe` | the manifest |
| **Compile** | recipe → five outputs | build package | the backends |
| **Build** | reality meets the package | the thing | **the mismatch ledger** |
| **Revise** | deltas → library changes | `lib/process/` | **the library** |
| **Repeat** | next project starts higher | a cheaper build package | **the compounding** |

**The four assets, ranked by how hard they are to copy:**

1. **The mismatch ledger** — nobody else has your errors.
2. **The gate corpus** — nobody else has your fifty gated parts.
3. **The process library** — nobody else has your eight primitives, tuned.
4. **The backends** — the most copyable, and the least important.

**And the sentence that makes the paradigm testable:** *the second project of a kind must be measurably cheaper than the first, and the reason must be a file in the repo.* **If it is not, the agent produced a one-off, and the whole idea is a description of a conversation rather than a capability.**

---

## 10. Failure modes, named before they arrive

| Failure | What it looks like | The fix |
|---|---|---|
| **Spec drift** | the thing is beautiful and does not husk hazelnuts | the acceptance test is written before the recipe |
| **False precision** | ±0.1 mm tolerances on a hand-built bench | tolerances declared per process, per feature |
| **Instruction bloat** | a 60-page manual nobody reads | 20-minute steps, each with one check |
| **CADthink returns** | the agent ships a model "for reference" | the deliverable list is closed; models live in `intermediate/` |
| **The human backend ignored** | a design requiring kneeling | the body is question two |
| **Agent-authored fiction** | an unknown resolved by assumption | blocking unknowns block |
| **The one-variant decision** | the agent chose on the client's behalf | three variants, differing in kind |
| **The unclosable library** | every project starts from zero | the second project test (§9) |
| **The test that cannot fail** | "verify it looks right" | every acceptance test has a failure mode |

---

## 11. The twelve-week build, dated

| Weeks | What is built | The proof | Done when |
|---|---|---|---|
| **1** | the seven objects as templates: `needs.toml`, `unknowns.md`, `decisions.md`, `CARD.md`, `build/`, `test/`, `lib/` | a repo a stranger can open | all seven exist and are empty-but-schema'd |
| **2** | the ten-question interview, scripted, with an agent | a manifest for a real project | the client recognises his own requirements |
| **3** | the eight primitives as code, with tests | `cut/join/form/place/finish/plant/seam/test` | each primitive has a test that can fail |
| **4** | the cut-list backend (CSV + nesting) | a real part list, with sheet yield | yield ≥ 85%, parts sum to the design |
| **5** | the procedure backend (prose + checks) | a novice builds step 1–7 unaided | no question asked at any step |
| **6** | the CNC/laser backend (DXF) | one panel cut by a shop | part fits the design within tolerance |
| **7** | the acceptance-test backend | A1–A5 for the bench | each test has a measurable fail |
| **8** | three variants, three branches, three worktrees, three panes | the comparison table | the client chooses with evidence |
| **9** | the mismatch ledger and the revision loop | the bench built, four deltas recorded | library changed in four places |
| **10** | the second project of the same kind | time and cost comparison | ≥25% cheaper, traceable to `lib/` |
| **11** | the artisan backend: a sculpture or a planting, no machine | instructions for hands only | a person who is not the designer follows them |
| **12** | the promotion run | three build-ready packages, signed | none contains a model as the deliverable |

**The failure that ends this honestly:** if week 5 produces a procedure that a stranger cannot follow, or week 10 produces no measurable improvement, **the paradigm is a memo and should be deleted.** Same standard as every other paper in this series.

---

## 12. Conclusion

**The vision is not a model, and the deliverable is not a package.** The deliverable is **a build package: five outputs, one decision, and the evidence behind it.**

**What the agent must communicate is seven objects**, and none of them is a screenshot: the **needs manifest** (what the thing must do, with tests), the **unknowns register** (what the agent had to assume, and how cheaply to resolve it), the **decision ledger** (what was decided, by whom, on what evidence), **three variants** (never one), the **build package** (machine program, cut list, procedure, bill, test), the **mismatch ledger** (where reality disagreed, in millimetres), and the **process library** (the reusable code the agent wrote, so the next one is cheaper).

**What pi and herdr are for:** pi is the interviewer, the compiler writer and the verifier; herdr is four panes for four different conversations — intent, compiler, backend, build log — because collapsing those four into one model window is exactly what makes CAD packages feel like forms. **The branch is the interpretation; the workspace is the conversation; the gate is the sentence the human reads.**

**And the deepest break with CADthink, which is the whole point:** *a pair of hands is a backend.* It has a capability envelope, an error model, a patience budget and a price. **Instructions are compiled for it**, with tolerances declared per feature, checks that can fail, and a step length a man of 67 can actually sustain in a cold shed.

**The final test of the whole paradigm, in one question:** *can you hand the output to someone who has never seen the software, and can they build the thing without asking you a question?* **If yes, you have compiled an intention. If no, you have produced a model and called it a plan.**

**Soli Deo gloria.**

---

## Reading and tools, tiered as elsewhere

**Tier A — process and human factors**
- Any decent shop manual or joinery text (the *procedure* is a genre with a long history; the paradigm borrows its form, not its content).
- WikiHouse (flat-pack housing as a cut list — the closest existing example of a complete build package); Open Source Ecology (machines and their build instructions).
- ISO 10303 / STEP and 3MF for machine interchange; DXF for cut lists; IFC for building models; FAO-56 (pyfao56) for irrigation; farmOS for the record.

**Tier B — the compiler's substrate**
- OCCT / Manifold / Truck for geometry-as-substrate; `ruststep`, `dxf`; Gmsh; `rerun` for the agent's eyes.
- MCP and `rmcp` for tool exposure; `git worktree`, `jj` for interpretation branches; pi + herdr for the four panes.

**Tier C — the search targets that would make this real**
- anyone publishing **machine-readable DFM rules**; anyone publishing **build packages with mismatch ledgers**; the "text-to-CAD" line, judged only by whether it produces instructions rather than models.
