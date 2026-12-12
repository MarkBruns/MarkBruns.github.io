# Open Geometry

**A 2027 strategy and annotated bibliography for AI-heavy, Rust-first open CAD / CAE / EDA — and what to do with it for every form of manufacturing**

**Mark Bruns · written 2026-12-11, aimed at the 2027 state of the art**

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


## 0. How to read this, and the honesty clause

**No link in this document was fetched.** This machine has no browsing session in front of me, so every repository, community and claim below is a **recollection**, and every one of them carries a verification tier. That is not a disclaimer bolted on at the end; it is the paper's method, because a bibliography that cannot be audited is a rumour with footnotes.

| Tier | Meaning | What you may do with it |
|---|---|---|
| **A** | I am confident this exists, is what I say it is, and was active at the end of my knowledge | use it, verify the version |
| **B** | I am confident it exists; activity, licence or API details need checking | verify before depending on it |
| **C** | The *class* is certain; the named example is a likely instance | treat as a search target, not a citation |
| **D** | A named comparator that is **not** open source | read for benchmark, not for dependency |

**§10 is a one-hour protocol that converts every tier into verified fact.** Run it before you spend a month on any of this. The rest of the paper is designed to be *wrong in a checkable way* rather than plausible in an uncheckable one.

**This is a parts list, not a survey.** Every entry is here for one reason: it is something you can put in a toolchain that compiles an intention into a buildable artefact. **A package that is merely interesting, merely popular, or merely the thing everyone was talking about in 2026 does not earn a row** — and the rows that survive a revision are the ones that shipped, stayed small, and could be driven by an agent. The rear-view mirror is not in scope; the objective is.

**The date convention.** Today is 2026-12-11. Everything below is aimed at **the 2027 state**, which means: the thing must have shipped in 2025–2026, be Rust-or-Rust-adjacent, and be built to be driven by an agent rather than a mouse. **A 2022-era tool that is merely still maintained is not in scope**, and where I mention one it is as a *substrate* — something you consume, not something you bet on.

---

## 1. The thesis, in nine sentences

1. **The bottleneck stopped being geometry and became trust.** Kernels are good enough; what is missing is a way to believe that a model, a board or a mesh is *correct* when an agent wrote the code that produced it.
2. **Rust is the only mainstream language where the compiler is a reviewer.** Ownership, exhaustive matching, no null, no UB by default, plus a mature verification stack (§4), means an agent's geometry code can be *mechanically* checked rather than read.
3. **Therefore the strategic asset is not a CAD application. It is a set of headless geometry services with machine-checkable invariants**, exposed over an API an agent can drive.
4. **The winning architecture is boring:** a permissively-licensed kernel, a thin Rust core, a property-test corpus of manufacturable parts, and a command-line that returns JSON.
5. **The test corpus is the moat.** Anyone can wrap OCCT; the person who owns 5,000 parts with gates — watertight, manifold, mass properties, DFM rules, round-trip conformance — owns the ability to *trust* the wrapper.
6. **EDA is further ahead than CAD**, because KiCad's IPC API and the open-silicon flow (Yosys → nextpnr → OpenROAD → Tiny Tapeout) gave agents a real, scriptable, end-to-end ladder years before CAD had one.
7. **CAE is the weakest layer** — precise, mature, and almost entirely C++/Fortran/Julia/Python, with Rust providing only infrastructure (sparse solvers, meshing, visualisation). That gap is an opportunity, not a verdict.
8. **Communities are the real dependency.** OCCT's forum, KiCad's dev list, OpenROAD's Slack, Rust's Zulip and Discord: these are where a 2027 capability is actually discovered, and they are cheaper to join than any licence is to buy.
9. **The exploit is manufacturing-shaped:** every process has one open format and one geometric gate, and the winning move is to own the gate, not the GUI.

---

## 2. The landscape in one map

| Layer | What it does | Where the contest is | Who is ahead | The Rust angle |
|---|---|---|---|---|
| **Kernels** | exact B-rep, CSG, NURBS, F-Rep | robustness at scale, licence | OCCT (B-rep), Manifold (CSG), CGAL (exact) | Truck, Fornjot, `opencascade-rs` |
| **Language** | who writes the geometry code | productivity vs verifiability | C++ today; Rust climbing | the compiler-as-reviewer thesis |
| **Interchange** | STEP, 3MF, DXF, Gerber, GDSII, IFC | round-trip fidelity | STEPcode, OCCT's exchange, `ruststep` | `ruststep`, `dxf` |
| **EDA** | schematic → PCB → fab | scriptability | KiCad + IPC API, tscircuit | Veryl, Spade, `rhdl` |
| **Open silicon** | RTL → GDS | access to PDKs | OpenROAD, OpenLane, Tiny Tapeout | Amaranth (Python), Calyx |
| **CAE** | stress, flow, thermal | solver quality | FEniCSx, OpenFOAM, Julia | `faer`, `parry`, `rerun` |
| **CAM** | toolpaths, slicers, G-code | trust in the post-processor | PrusaSlicer/Orca, FreeCAD Path | thin Rust post-processors |
| **Agent interface** | how a model drives all of it | the protocol | MCP | `rmcp`, headless CLIs |
| **Verification** | why you believe it | the whole game | Rust's tooling | Miri, Kani, Verus, proptest |

**Read the two right-hand columns together and the strategy writes itself:** the left column is a mature pile of C++ you do not want to rewrite; the right column is where a small team can own the *trust* layer cheaply.

---

## 3. Layer one: kernels and geometry cores

The entry schema is the same throughout: **what it is · why it matters in 2027 · stack and licence · the API surface · status · what to watch · what to try in ten minutes.**

### 3.1 OCCT — Open CASCADE Technology **[A]**

- **What.** The reference open B-rep kernel: solids, NURBS, booleans, fillets, STEP/IGES exchange, plus a data-exchange suite. Twenty-five years of C++ and every open CAD application of consequence sits on it.
- **Why it matters in 2027.** It is the only open kernel with the *breadth* to cover all forms of manufacturing — from a machined bracket to a moulded housing — and it is the substrate every agent-written CAD stack will eventually call.
- **Stack and licence.** C++; **LGPL-2.1 with an exception** that permits linking from non-LGPL code (verify the current wording; it is the single most important licence question in this paper).
- **API surface.** C++ classes; a documented STEP/IGES reader-writer; no canonical Rust API of its own.
- **Status.** Maintained by Open Cascade SAS (Capgemini); releases are frequent.
- **Watch.** The exception's wording, and whether a Rust wrapper reaches *parity* rather than wrapping the easy 20%.
- **Try in ten minutes.** Write a STEP file from a script, read it back, and diff the mass properties. That round trip is your first gate.

### 3.2 Manifold **[A]**

- **What.** A guaranteed-manifold CSG library (Elalish), designed so that boolean results are *always* topologically sound — the property that makes generative code trustworthy.
- **Why it matters in 2027.** It is the cleanest answer to "the boolean failed" — a class of failure that has wasted more CAD engineering hours than any other — and it was adopted as a backend by OpenSCAD, which means the code-CAD world's default. **[verify the version that made it default]**
- **Stack and licence.** C++ with bindings (Rust among them — verify the crate name and maintenance); permissive licence (**Apache-2.0**, verify).
- **API surface.** A small, memorable CSG API: primitives, transforms, booleans, hulls, extrude/revolve.
- **Status.** Active; a fast-moving project with a small core team.
- **Watch.** Rust binding maturity; whether the library grows an F-Rep or stays strictly mesh/CSG.
- **Try.** Rebuild one part of yours by CSG only, and check watertightness with a validator, not by eye.

### 3.3 CGAL **[A]**

- **What.** Exact-arithmetic computational geometry: arrangements, meshing, Boolean operations on Nef polyhedra, Voronoi, straight skeletons, and the arithmetic that makes "exact" mean exact.
- **Why it matters in 2027.** When an agent generates geometry, the failures you cannot see are *numerical*. CGAL is the reference for what "robust" costs, and its licence is the reference for what permissive means.
- **Stack and licence.** C++ header-mostly; **GPL-3 / commercial dual** — which is precisely why it is a *benchmark and a fallback*, not a dependency for a product.
- **Watch.** The commercial terms; whether any Rust binding survives.
- **Try.** One exact-arithmetic predicate and one inexact one on the same near-degenerate input; watch one lie and one not.

### 3.4 Truck **[B]**

- **What.** A Rust CAD kernel: NURBS curves and surfaces, B-rep topology, tessellation, boolean operations in progress.
- **Why it matters in 2027.** It is the most credible *Rust-native* B-rep attempt, and therefore the clearest read on whether the language thesis holds for kernels rather than for wrappers.
- **Stack and licence.** Pure Rust; permissive (verify: MIT/Apache-2.0 dual is the norm).
- **API surface.** Library only; no application, by design.
- **Status.** Active development, small team, partial coverage. **[verify coverage of booleans and STEP]**
- **Watch.** Boolean robustness; STEP import/export; whether it converges on OCCT parity or deliberately stays narrow.
- **Try.** Sweep a profile into a solid, fillet an edge, export, and see what breaks first.

### 3.5 Fornjot **[B]**

- **What.** A code-CAD kernel in Rust with a clear, opinionated architecture, aimed at "CAD in code, validated by tests" rather than at a GUI-first product.
- **Why it matters in 2027.** It is the project that most explicitly treats **geometry as testable software**, which is the thesis of this paper in kernel form.
- **Stack and licence.** Rust; MPL-2.0 (verify).
- **API surface.** Library; example models in the repo are the documentation.
- **Status.** Pre-1.0, active, small. **[verify]**
- **Watch.** Whether it targets manufacturing-grade export (STEP) or stays in the mesh/CSG world.
- **Try.** Run its examples, then add one property test of your own (volume conserved under translation).

### 3.6 `opencascade-rs` (OCCT bindings) **[B]**

- **What.** Rust bindings and a safe wrapper over OCCT, aiming at "use the mature kernel, write the application in Rust".
- **Why it matters in 2027.** This is the pragmatic path for a one-person capability: **do not rewrite twenty-five years of B-rep; wrap it, gate it, and put a compiler in front of it.**
- **Stack and licence.** Rust + C++ FFI; inherits OCCT's LGPL-with-exception (the binding's own licence is permissive — verify the combination).
- **Watch.** Coverage, build pain (OCCT is a large C++ dependency), and whether the wrapper exposes *shape healing* rather than only construction.
- **Try.** Build a box, cut a cylinder, export STEP, and reimport with mass properties compared.

### 3.7 `ruststep` **[A]**

- **What.** An ISO 10303 (STEP) parser/early-stage toolkit in Rust — the exchange format that decides whether your geometry survives contact with another factory.
- **Why it matters in 2027.** **Interchange is where open CAD actually fails**, and a Rust parser is the difference between "our models work" and "our models work here".
- **Stack and licence.** Rust; permissive (verify).
- **Watch.** AP242 coverage; schema extensibility; whether a writer appears to match the reader.
- **Try.** Parse a vendor STEP file and report entity counts by type — the cheapest possible diagnostic of a part's complexity.

### 3.8 STEPcode (NIST) **[A]**

- **What.** The NIST reference implementation of STEP (AP203/AP214/AP242 subsets), C++ with Python bindings.
- **Why it matters in 2027.** It is the *test oracle* for interchange: if your writer disagrees with STEPcode's reader, the writer is probably wrong.
- **Stack and licence.** C++/Python; permissive-ish (NIST terms — verify).
- **Try.** Round-trip one file through STEPcode and through OCCT and compare the entity streams.

### 3.9 libfive **[B]**

- **What.** F-Rep (function representation) solid modelling with a Scheme front-end and C++/Rust bindings; the intellectual ancestor of a lot of implicit CAD.
- **Why it matters in 2027.** Implicit/F-Rep is the natural output of a *generative* model — an LLM can write a distance function far more reliably than it can sequence booleans.
- **Watch.** Whether anyone has ported its evaluator to GPU/WASM cleanly.
- **Try.** Write one SDF for a bracket, mesh it, and check the volume against the analytic value.

### 3.10 What is *not* here, on purpose

| Excluded | Why |
|---|---|
| GUI-first parametric CAD applications as the *target* | they are consumers of a kernel, not a capability you can own |
| 2020–2022 "code CAD" wrappers with no maintenance | they are tutorials with a licence |
| Closed "text-to-CAD" services (Zoo, Backflip, Adam — **Tier D**) | read as benchmarks; their APIs are the thing to beat, not to build on |
| Anything whose licence forbids commercial use | a capability you cannot exploit is a hobby |

### 3.11 The licence table, because it decides the architecture

| Project | Licence (verify) | What it permits | What it forbids |
|---|---|---|---|
| **OCCT** | LGPL-2.1 **with exception** | linking from proprietary code, with the exception | static linking without the exception's conditions |
| **CGAL** | GPL-3 / commercial | academic and GPL use | embedding in a proprietary product without paying |
| **Manifold** | Apache-2.0 | anything, with patent grant | nothing much |
| **Truck / Fornjot** | MIT/Apache-2.0 (verify) | anything | nothing much |
| **KiCad** | GPL-3 | use, modify, redistribute | linking proprietary plugins in-process (the IPC API exists to avoid exactly this) |
| **Yosys** | ISC | anything | — |
| **OpenROAD** | Apache-2.0 | anything | — |
| **OpenFOAM** | GPL-3 | anything GPL-compatible | proprietary distribution |
| **CalculiX** | GPL-2 | anything GPL-compatible | proprietary distribution |
| **FEniCSx** | LGPL/GPL mix | library use, sometimes | some commercial embedding |
| **Julia packages** | MIT (typical) | anything | — |
| **`rerun`, `faer`, `nalgebra`** | Apache-2.0 / MIT dual | anything | — |

**The architectural consequence, stated plainly:** *a proprietary product can sit on OCCT-with-exception, Manifold, Truck, OpenROAD and anything Rust; it cannot sit on CGAL, OpenFOAM or KiCad in-process without either paying or going GPL.* **That single table eliminates half the candidates before any code is written**, and it is the kind of thing an agent will never tell you because it does not read licence headers as a design constraint.

---

## 4. Layer two: the language question, and why the compiler is the reviewer

### 4.1 The argument, stated once and then abandoned to the evidence

An agent that writes geometry writes *code that produces numbers that a machine must cut metal with*. The failure modes are not stylistic: a non-manifold solid, an off-by-one in a fillet radius, a tolerance that makes a part un-manufacturable, a buffer overrun in a tessellator. **Three of those four are caught by a type system and a property test; the fourth is caught by a borrow checker and a fuzzer.**

| Property you need | C++ | Python | Rust |
|---|---|---|---|
| memory safety without review | no | yes (via the interpreter) | **yes** |
| absence of data races | no | n/a | **yes** |
| exhaustive handling of cases | no | no | **yes** (`Result`, `enum` match) |
| performance near the metal | **yes** | no | **yes** |
| an agent can refactor safely at scale | no | partially | **yes** |
| machine-checkable proof of invariants | partial | no | **yes** (Kani, Verus, Creusot) |

**The thesis in one line:** *Rust's advantage is not speed; it is that an agent's output can be **rejected by a compiler** before a human reads it, and then **proved** by a model checker before a machine cuts it.*

### 4.2 The verification stack that makes the thesis true **[A/B each]**

| Tool | What it checks | Why it belongs in a geometry pipeline | Tier |
|---|---|---|---|
| **Miri** | undefined behaviour in unsafe code and FFI paths | your OCCT wrapper is `unsafe`; Miri is how you find out | A |
| **Kani** | bounded model checking of Rust (assertions, panics, overflow) | prove "this Boolean never panics on these ranges" | B |
| **Verus** | SMT-backed verification of functional correctness | prove a mass-property routine is arithmetically right | B |
| **Creusot / Prusti** | deductive verification via annotations | smaller footprint than Verus; good for library invariants | B |
| **proptest / quickcheck** | property-based testing | "volume is conserved under rigid transform" as an executable law | A |
| **cargo-fuzz / arbitrary** | coverage-guided fuzzing | STEP parsers and tessellators are the two places to fuzz | A |
| **cargo-mutants** | mutation testing | tells you whether your tests would notice an agent's subtle change | A |
| **loom** | concurrency model checking | if a job queue feeds your geometry worker | B |
| **insta** | snapshot testing | golden geometry hashes, toleranced | A |
| **nextest** | fast, isolated test runner | the difference between a 90-second and a 9-minute gate | A |
| **rust-analyzer** | the LSP that makes agent edits tractable | without it, LLM refactors of Rust are guesswork | A |

**The gate this produces, and it is the paper's central recommendation:** *no agent-authored geometry merge without (1) the compiler, (2) a property test, (3) a golden-hash snapshot, and (4) a manufacturability check.* Four gates, all automatable, all cheap, and each one catches a class of failure the others miss.

### 4.3 Build systems and reproducibility **[A/B]**

| Tool | Why it matters here | Tier |
|---|---|---|
| **Buck2** | Rust-written, multi-language, hermetic builds; the only realistic way to make a C++ kernel + Rust core + Python glue reproducible | B |
| **Nix / Nixpkgs** | bit-reproducible toolchains — the difference between "it built" and "it builds for the customer" | A |
| **Cargo + `cargo-vendor`** | offline, pinned dependency trees; the supply-chain answer for a one-person shop | A |
| **`cargo-deny` / `cargo-audit`** | licence and CVE gates in CI | A |

**The strategic point:** a CAD capability that cannot be rebuilt from a lockfile in five years is not a capability; it is a machine in a basement. **Reproducibility is a manufacturing requirement, not a developer convenience.**

### 4.4 The other languages, ranked honestly

| Language | The honest role in 2027 | Where it wins | Where it loses |
|---|---|---|---|
| **Python** | the orchestration layer: CadQuery, build123d, FEniCS, Amaranth, OpenROAD scripts | fastest to write, best AI training data | no performance, no type discipline |
| **Julia** | the real open CAE language: Ferrite.jl, Gridap.jl, Trixi.jl, TopOpt.jl | solvers, AD, numerics | ecosystem size, deployment |
| **TypeScript** | the schematic/PCB-as-code layer: tscircuit | browser-native, React model, great for agents | numeric performance |
| **C++** | the kernels you consume, and should not rewrite | performance, maturity | memory safety, agent refactors |
| **Rust** | the *trust* layer: wrappers, validators, post-processors, services | verifiability, deployment (single binary), WASM | kernel maturity, compile times |
| **Scala / Coq / MLIR** | HDL and compiler research: Chisel, SpinalHDL, Calyx | hardware description | small talent pool |

**The composition that follows from the table:** *Python to explore, Rust to ship, Julia to simulate, C++ to consume, TypeScript to wire.* **Any stack that tries to do all five in one language is a religion, not a plan.**

### 4.5 How AI actually writes geometry right now: four patterns, ranked by evidence

The question is not "can an LLM do CAD". It is **which of four mechanisms is real**, because each one implies a different architecture.

| Pattern | What the model produces | Evidence status | The architecture it implies |
|---|---|---|---|
| **1. Code generation** — the model writes a program (CadQuery/build123d/Truck/OpenSCAD) that builds the part | source code | **the most proven**; it inherits the whole code-LLM literature | compiler + gate corpus + snapshot tests (§4.2) |
| **2. IR synthesis** — the model emits a typed intermediate representation (a feature tree, a constraint graph) which a kernel executes | a data structure | promising, less standardised | you own a schema; the kernel becomes a backend |
| **3. Learned generative kernels** — diffusion/autoregressive models over B-rep or mesh | geometry directly | research-grade (DeepCAD, SkexGen, **BrepGen**, Text2CAD, and the CAD-Coder line of work; **Tier C, verify**) | unusable as a capability today; usable as a **suggestion engine** |
| **4. Agent + verifier loops** — model proposes, tool checks, model repairs, gate decides | a validated part | **the practical frontier**, and the only one that produces trust | MCP tools, JSON errors, a gate that cannot be talked out of failing |

**The ranking matters because it removes a fantasy.** Pattern 3 is what gets the headlines and pattern 1 is what ships; **pattern 4 is what makes either of them safe**, and it is the only pattern where a one-person team has an advantage, because the verifier is cheaper to build than the model.

**The research stream to watch, not to depend on:** B-rep diffusion and autoregressive B-rep generation (BrepGen and its successors), text-to-CAD datasets (Text2CAD, DeepCAD), and the "code-verification" line that asks whether a generated CAD program *satisfies a stated property* (CADCodeVerify-style work). **All Tier C: the class is certain, the papers move fast, and none of it is a dependency yet.**

**The line to hold:** *a generative model that cannot state its own invariants has produced a suggestion, not a part.* Which is why every entry in §3 and §5 is judged by one question — **can it be gated?**

---

## 5. Layer three: EDA and open silicon — the furthest-ahead layer

EDA is where an agent has had a *real* end-to-end ladder for longer than CAD, and therefore where the strategy can be copied rather than invented.

### 5.1 KiCad and its IPC API **[A]**

- **What.** The dominant open EDA suite: schematic, PCB, 3D, DRC, plus a growing scripting story. The key 2025-era change is the **IPC API** (protobuf over nng), which lets external programs *drive a live session* instead of editing files behind its back.
- **Why it matters in 2027.** An agent that can query and mutate a live board — place, route, run DRC, read netlists — is the first genuinely scriptable PCB workflow in open source. **[verify API stability and version]**
- **Licence.** GPL-3 for the application; the IPC API is designed to be usable from other licences (verify the boundary).
- **Watch.** API coverage; the Python client; whether DRC results become a structured, agent-consumable artifact.
- **Try.** Launch KiCad headless-ish, connect the IPC client, and dump every net with its pad count — that JSON is your first board-level gate.

### 5.2 tscircuit **[B]**

- **What.** "React for circuits": PCB and schematic as TypeScript components, rendered and exported, with an autorouter and a `circuit-json` intermediate representation.
- **Why it matters in 2027.** It is the only serious attempt to make **electronics-as-code with a modern type system and an LLM-friendly syntax**, which makes it the natural bridge between an agent and a fab house.
- **Stack and licence.** TypeScript; MIT (verify).
- **Watch.** Autorouter quality; Gerber/ODB++ conformance; whether a Rust core appears for the router.
- **Try.** Write a 555 blinker as TSX, export Gerbers, and run the output through an independent Gerber parser.

### 5.3 Horizon EDA, LibrePCB, gEDA, pcb-rnd **[A/B]**

- **What.** The rest of the open EDA field: a modern C++ suite with a real data model (Horizon), a user-friendly C++ suite (LibrePCB), the historical GNU tools, and a modular C toolkit with strong scripting (pcb-rnd).
- **Why it matters.** They are the *second source* for every claim KiCad makes, and second sources are how a capability survives a governance failure.
- **Watch.** Whether any of them adopts an IPC-style live API. The one that does becomes the scripting target.

### 5.4 Yosys + nextpnr + OpenROAD + OpenLane + Tiny Tapeout **[A]**

- **What.** The open-silicon ladder: Verilog synthesis (Yosys), FPGA place-and-route (nextpnr), ASIC RTL-to-GDS (OpenROAD), the scripted flow around it (OpenLane), and the shuttle that lets an individual put a design on real silicon (Tiny Tapeout).
- **Why it matters in 2027.** This is **the only complete open manufacturing chain in existence** — design, verify, place, route, tape out — and it is therefore the model for what a "full-stack open CAD" would have to look like for mechanical parts.
- **Stack and licence.** C++/Tcl/Python; mostly permissive (Apache/BSD) with some GPL tools **[verify per project]**.
- **Watch.** Open PDKs (Sky130 and successors), the OpenROAD *flow* scripts as the real product, and whether AI-driven place-and-route (RL or learned cost models) enters the flow.
- **Try.** Run the smallest OpenLane design end-to-end and read the timing report. The report is the gate.

### 5.5 HDLs with a Rust accent: Veryl, Spade, `rhdl`, Amaranth, Chisel, SpinalHDL, Calyx **[B/A mix]**

| Project | What it is | Why it is in this paper | Tier |
|---|---|---|---|
| **Veryl** | a Rust-inspired HDL that transpiles to (System)Verilog | the closest thing to "Rust ergonomics for hardware" | B |
| **Spade** | a Rust-like HDL with a real compiler | type-driven hardware, agent-friendly | B |
| **`rhdl`** | hardware description as Rust macros | zero new syntax; Rust's type system only | B |
| **Amaranth** | Python HDL with a strong type and simulation story | the pragmatic, best-documented open HDL | A |
| **Chisel / SpinalHDL** | Scala-embedded HDLs with big industrial use | proven at scale; heavy toolchain | A |
| **Calyx** | an MLIR-based intermediate language for hardware | the compiler-infrastructure answer; where an AI would plug in | B |

**The finding:** hardware description is *ahead* of geometry description in exactly one respect — **it has intermediate representations that a compiler can reason about.** CAD's equivalent (a typed, verifiable geometry IR) barely exists, and §11 proposes building one.

### 5.6 SPICE and analogue **[A/B]**

- **ngspice** (C, the reference open simulator), **Xyce** (Sandia, C++, large-scale), **Gnucap**, and the analogue side of KiCad. Also **`spice` bindings and Rust wrappers** for driving them from a service layer **[B]**.
- **Why it matters.** Analogue is where a board fails *silently*, and an agent needs a simulator it can script, not a GUI it can click.

### 5.7 Gerber, ODB++, IPC-2581, and the fab handoff **[A/B]**

- **`gerbonara`** (Python, modern Gerber/XNC parsing), **`pcb-tools`** (older), **`gerber-types`** and `gerber` crates in Rust **[B]**, plus **KiCad's own exporters**.
- **Why it matters.** The fab handoff is the *manufacturability gate* of electronics: layer count, annular rings, solder mask expansion, drill hits. **A board that DRC passes and a fab rejects is the PCB equivalent of a non-manifold solid.**

---

## 6. Layer four: CAE — precise, mature, and the weakest link for an agent

The honest verdict first: **open CAE is decades ahead of open CAD in physics and decades behind it in agent-friendliness.** Almost every serious solver is a Fortran/C++/Python/Julia artifact designed for a human with a mesh file.

| Project | What it is | Language | Why it is in the list | Tier |
|---|---|---|---|---|
| **FEniCSx** | finite elements as a DSL (UFL) with fast assembly | C++/Python | the best "describe the PDE, not the matrix" workflow | A |
| **MFEM** | finite elements as a C++ library, GPU-ready | C++ | performance and modern hardware | A |
| **deal.II** | the most complete C++ FEM library | C++ | mesh adaptivity and documentation | A |
| **CalculiX** | implicit/explicit structural solver with an Abaqus-like input deck | C/Fortran | the open structural workhorse, and the format everyone converts | A |
| **Code_Aster** | large French structural/thermal suite | Fortran/Python | depth; heavy deployment | A |
| **OpenFOAM** | CFD, finite volume | C++ | the open CFD standard | A |
| **SU2** | adjoint-based CFD/optimisation | C++ | design optimisation, not just simulation | A |
| **Elmer** | multiphysics (thermal, EM, structural) | Fortran/C | the multiphysics gap-filler | A |
| **MOOSE** | multiphysics framework from INL | C++ | a *framework* for building simulators | A |
| **Ferrite.jl** | FEM in Julia with a clean API | Julia | the most pleasant open FEM to script | A |
| **Gridap.jl** | PDEs as a mathematical DSL | Julia | closest to "write the equation" | A |
| **Trixi.jl** | high-order DG for hyperbolic PDEs | Julia | modern numerics, scriptable | A |
| **TopOpt.jl** | topology optimisation | Julia | generative design under constraints | B |
| **Gmsh** | meshing (and its SDK) | C++/Python | the universal pre-processor | A |
| **TetGen / fTetWild** | tetrahedral meshing / robust wild meshing | C++ | the step that fails most often | A |
| **`faer`** | dense/sparse linear algebra in Rust | Rust | the missing Rust numerics substrate | A |
| **`nalgebra`, `sprs`, `argmin`** | geometry algebra, sparse, optimisation | Rust | enough to build small solvers | A |
| **`parry` / `rapier`** | collision and rigid-body physics | Rust | clearance, interference, mechanism motion | A |
| **`rerun`** | time-series visualisation of 2D/3D data | Rust | **the agent's eyes**: log a mesh, a field, a toolpath | A |

**Three strategic readings of that table:**

1. **Julia is the language of the CAE *front end*** — describing a problem — while C++/Fortran owns the *back end*. An AI agent will write Julia far more reliably than it writes a `.inp` deck by hand.
2. **Rust's role in CAE is infrastructure, not physics**: linear algebra, meshing glue, collision, and visualisation. That is a real, ownable niche, and it is the layer this paper cares about.
3. **`rerun` may be the most under-rated item in the entire bibliography.** An agent that can *see* its own geometry, field and toolpath — as logged data, not as a screenshot — can be gated on visual invariants. Watch it.

---

## 7. Layer five: manufacturing, formats, and the gate each process needs

"All forms of manufacturing" is a claim that has to be cashed process by process. Here is the cash.

| Process | Open format that matters | Open tool that produces it | The gate (what "correct" means) | Rust/AI angle |
|---|---|---|---|---|
| **Additive (FFF/SLA)** | 3MF (preferred), STL (legacy) | PrusaSlicer, OrcaSlicer, Cura, Bambu Studio | watertight, manifold, min wall, overhang ≤ limit, supports present | a Rust 3MF validator + slicer-output checker **[B]** |
| **Additive (metal)** | 3MF, STEP + AMF | OpenSCAD → slicers; research flows | support/tolerance/thermal rules | DFM rule engines are all open-field |
| **CNC milling** | STEP + toolpath (G-code) | FreeCAD Path, `pycam`, `gcode` crates **[B]** | tool access, min internal radius, fixture, stock | Rust post-processor + collision check (`parry`) |
| **Turning** | STEP, DXF profiles | FreeCAD, LinuxCNC toolchain | tool clearance, chuck clearance | same |
| **Sheet metal** | DXF (flat), STEP (formed) | FreeCAD SheetMetal, `dxf` crate | bend allowance, K-factor, relief cuts | a Rust bend calculator with property tests |
| **Injection moulding** | STEP + DFM report | FreeCAD/OCCT analysis + custom | draft angle, wall thickness, sink, gate | **the biggest open gap in DFM** |
| **Casting/forging** | STEP + drawing | OCCT + rules | draft, fillet, shrinkage allowance | rule engines |
| **PCB** | Gerber X2, ODB++, IPC-2581 | KiCad, tscircuit, gerbonara | annular ring, clearance, layer count, drill | IPC API + structured DRC as JSON |
| **IC** | GDSII, OASIS, LEF/DEF | OpenROAD, Magic, KLayout | DRC/LVS, timing, density | learned P&R; RL cost models |
| **Composites / textiles** | DXF, custom | mostly research | drape, fibre orientation | **weakest open area; an opportunity** |
| **Assembly** | STEP AP242 + PMI | OCCT, STEPcode | interference, tolerance stack, mating | Rust tolerance-stack solver |

**The rule that falls out of the table:** *every process has exactly one gate, and the gate is always a set of geometric predicates plus a conformance test.* **Owning the gate is cheaper than owning the modeller, and it is the thing a customer will pay for.**

---

## 8. Layer six: the agent interface — MCP, headless CLIs, and the new plumbing

This is the layer that changed most recently, and the one a 2027 capability will be built on.

### 8.1 MCP (Model Context Protocol) **[A]**

- **What.** A JSON-RPC protocol for exposing tools, resources and prompts to a model, with a growing ecosystem of servers.
- **Why it matters in 2027.** It is the first *standard* way to give an agent a geometry kernel, a mesher, a solver or an EDA session **without writing a bespoke integration per model vendor**.
- **Rust angle.** `rmcp` (the Rust SDK) makes a single-binary MCP server trivial to ship **[B]**.
- **The pattern to build:** one MCP server per *capability* (not per application): `geom`, `mesh`, `fea`, `eda`, `cam`, `viz`. Each returns JSON with a `gates` array.
- **Try.** Wrap one OCCT operation as an MCP tool, then have an agent produce a part *and its gate report* in one call.

### 8.2 Headless-first CLIs **[A]**

- **The rule:** if a tool cannot be driven without a GUI, it is not available to an agent. **OCCT, Gmsh, CalculiX, ngspice, Yosys, nextpnr, OpenROAD, Klipper's tooling** all pass; most CAD does not.
- **The pattern:** a `--json` mode on every verb, and a nonzero exit code that means "gate failed", not "something went wrong".

### 8.3 The vision/rendering layer **[B]**

- **`wgpu`** (Rust GPU abstraction), **`bevy`** (Rust engine, usable for CAD viewers), **`rerun`** (logged visualisation), **`opencascade.js`** (OCCT in WASM) and **`three.js`** for browser viewers.
- **Why it matters.** An agent that can render a *turnaround* and diff it against a golden image has a cheap visual gate. This is the geometry equivalent of snapshot testing.

### 8.4 The commercial comparators, as benchmarks only (**Tier D**)

Zoo (text-to-CAD), Backflip, Adam, and the big vendors' generative features. **Read them as a specification of the experience to beat**: a prompt, a part, an export, a manufacturability report — in under five minutes. **Nothing in this paper depends on them.**

---

## 9. Communities: where the 2027 state is actually discovered

A repository tells you what exists. **A community tells you what is about to exist, and what is quietly broken.** Each entry: where it is, what it is for, what to ask, and the tier.

| Community | Where | What it is for | The question to ask | Tier |
|---|---|---|---|---|
| **Open CASCADE forum** | `dev.opencascade.org` (forum) | the kernel's own support channel; OCCT developers answer | "what is the current status of shape healing for STEP imports of X?" | A |
| **FreeCAD forum** | `forum.freecad.org` | the largest open CAD user/dev community on earth | "who is working on the Rust or headless path, and what blocks it?" | A |
| **KiCad developer list + forum** | `kicad.org` lists; `forum.kicad.info` | EDA direction, IPC API design | "what is the stability promise of the IPC API, and what is not exposed yet?" | A |
| **OpenROAD / OpenLane Slack** | invite via the OpenROAD project | open silicon flow, day-to-day | "which PDK and flow script is the current reference?" | A |
| **Tiny Tapeout Discord** | `tinytapeout.com` | shuttle logistics for individuals | "what would a first-time designer get wrong in week one?" | A |
| **Zero to ASIC / Matt Venn community** | course + chat | the on-ramp to open silicon | "which of the flow steps still needs a human?" | B |
| **Rust language Discord** | `discord.gg/rust-lang` | language questions with fast answers | "what is the state of `unsafe` FFI patterns for large C++ libs?" | A |
| **Rust Zulip** | `rust-lang.zulipchat.com` | the working groups; deeper than Discord | "who owns the FFI/interop guidance today?" | A |
| **Bevy Discord** | `bevyengine.org` | Rust rendering and ECS | "what is the cheapest way to render 10M triangles of a CAD mesh?" | A |
| **rerun Discord/GitHub** | `rerun.io` | data visualisation for agents | "can I log a B-rep and a mesh together with identifiers?" | B |
| **Fornjot / Truck Matrix rooms** | project repos | kernel design arguments | "what is the hardest part of booleans, and what would you do differently?" | B |
| **FEniCS Discourse** | `fenicsproject.discourse.group` | FEM, DOLFINx | "what is the current recommended path for a non-expert?" | A |
| **Julia Slack / Zulip** | `julialang.org` | Julia numerics | "which packages are production-grade for FEM today?" | A |
| **CFD-Online** | `cfd-online.com` | OpenFOAM and everything CFD | "what breaks first when a mesh comes from Gmsh?" | A |
| **CalculiX forum** | `calculix.de` (and the `ccx` list) | structural solver practice | "which element types are safe for contact problems?" | B |
| **MCP community** | the MCP GitHub org + Discord | protocol and servers | "what is the current recommended transport for a local server?" | B |
| **tscircuit Discord** | via the repo | PCB-as-code | "what is missing before I can trust the autorouter?" | B |
| **Hackaday.io** | `hackaday.io` | project logs and hard-won practical detail | search by process, not by tool | A |
| **OSHWA / Open Source Hardware** | `oshwa.org` | certification, licence practice | "what does certification require of my docs?" | B |
| **r/rust, r/cad, r/PrintedCircuitBoard** | Reddit | noise, with occasional gold | search for "manifold" and "STEP" failures | B |

**Two rules for using communities:** (1) **ask a question you could not answer from the README, and report the answer back** — that is the whole of the social contract; (2) **read the issue tracker before the chat**, because the tracker contains the failures and the chat contains the optimism.

---

## 10. The one-hour verification protocol

Every claim in this paper is tiered. **This is how you turn the tiers into facts in an hour**, and you should run it before committing a month.

| Minutes | Task | What it settles |
|---|---|---|
| **0–10** | `gh repo view <owner>/<name>` for the ten Tier-A entries; check `pushedAt`, licence and stars | that the project exists and is alive today |
| **10–20** | read the last ten closed issues of the three projects you intend to depend on | whether the maintainers answer, and what fails |
| **20–30** | clone one project, run its tests, and time the build | whether the toolchain is a week or an afternoon |
| **30–40** | export a part, then re-import with a *different* tool | the interchange gate |
| **40–50** | join one community and read 50 messages without posting | whether the culture is worth your attention |
| **50–60** | write the scorecard in §10.1 for three candidates | turns opinions into a table |

### 10.1 The scorecard (one row per candidate, filled in by hand)

| Column | What to write | The failure it catches |
|---|---|---|
| **Licence** | exact SPDX identifier | the LGPL/GPL surprise at month nine |
| **Language + bindings** | primary language; Rust/Python availability | the rewrite you did not budget for |
| **API surface** | headless? JSON? IPC? | "it only works in the GUI" |
| **Coverage** | which of your 5 real parts it handles | demos that handle cubes |
| **Tests** | are there property/fuzz tests? | code you cannot trust |
| **Activity** | commits in 90 days, issues closed | the abandoned dependency |
| **Governance** | one company, one person, or a foundation | the bus factor |
| **Build time** | clean build on your machine | the 40-minute CI you will stop running |
| **WASM/single binary** | can it ship to a browser or a container | deployment pain |
| **Agent fit** | can an agent call it and read the error? | everything in §8 |

**The gate for a dependency:** *nine of ten columns good, and the tenth named out loud.* A dependency with one silent weakness is a scheduled outage.

---

## 11. Six stream experiments for 2027, dated

Each is a month of evenings, each produces an artifact, each can fail.

| # | The experiment | The artifact | The failure that would teach the most | Verdict |
|---|---|---|---|---|
| **G1** | **The gate corpus** — 50 real parts, each with watertight/manifold/mass/DFM checks | a Rust test harness + a JSON report | if 50 parts cannot be expressed as predicates, the gate idea is wrong | Q1 2027 |
| **G2** | **OCCT behind a Rust service** — one binary, MCP-exposed, JSON in/out | `geom-mcp` v0.1 | FFI pain exceeds the value of the kernel | Q1 |
| **G3** | **The round-trip war** — STEP/3MF/DXF/Gerber through two independent tools each | a conformance matrix | the formats are less standard than advertised | Q2 |
| **G4** | **The Rust verification demo** — Kani + proptest on one mass-property routine | a CI job that rejects a subtle arithmetic bug | the tooling is not yet worth it for geometry | Q2 |
| **G5** | **KiCad IPC board gate** — an agent that places, checks DRC, exports, and reports | a board that a fab accepts first time | the API cannot see enough to be useful | Q3 |
| **G6** | **The DFM rule engine for moulding** — draft, wall, sink, gate | a rule set with 20 predicates | nobody has published the rules in machine form | Q3–Q4 |

**What the six have in common:** each one *consumes* a mature C++ tool and *produces* a Rust artifact with a gate. That is the exploit: **do not rewrite the kernel; own the trust.**

---

## 12. What this list gets wrong, and how you would know

| Likely error | How to detect it | What to do |
|---|---|---|
| **The projects moved** (renamed, archived, relicensed) | the one-hour protocol | re-tier, do not re-argue |
| **I named a project that was never real** | `gh repo view` returns 404 | strike it, and note it in the margin |
| **The Rust wrappers are thinner than I imply** | try to export STEP through one | fall back to C++ + `unsafe` + Miri |
| **The communities are dead or hostile** | read 50 messages before posting | find the next one; the map is not the territory |
| **The "2027" framing is early** | count how many entries shipped in 2025–2026 | if fewer than half, the paper is a 2026 paper |
| **The optimisation is the wrong optimisation** | does any of it make a part *manufacturable*? | cut anything that does not |

**The paper's own standing test:** *if in twelve months none of G1–G6 has produced a gate that rejected a real defect, this bibliography was a reading list and should be deleted.* That is the same rule the training papers use — **a claim without a date is a mood** — and it applies to advice as much as to exercise.

---

## 13. Appendix: the search strings, feeds and commands that keep this current

**GitHub topics to watch** (each is a live feed, not a list): `cad`, `brep`, `csg`, `parametric-cad`, `eda`, `pcb`, `fea`, `cfd`, `mesh-generation`, `step-file`, `3mf`, `gerber`, `verilog`, `hdl`, `rust-cad`, `mcp-server`.

**Search strings that find the 2027 state rather than the 2021 state:**

```
"rust" "brep" pushed:>2025-06-01
"occt" "rust" OR "opencascade-rs" pushed:>2025-06-01
"step" "parser" "rust" pushed:>2025-06-01
"mcp" "cad" pushed:>2025-09-01
"3mf" "validator" pushed:>2025-06-01
"dfm" "rules" pushed:>2025-01-01
"autorouter" "rust" pushed:>2025-01-01
"verus" OR "kani" "geometry"
```

**Feed patterns that cost nothing and never lie:**

- `https://github.com/<owner>/<repo>/releases.atom` — release notes as RSS, per project.
- `https://github.com/<owner>/<repo>/commits/main.atom` — the pulse, not the marketing.
- `https://lobste.rs/t/rust` and the `cad`/`hardware` tags; `https://news.ycombinator.com` search per project name.
- Your own `~/.local/bin/mzb-integrity.py` habit, applied here: **hash the list, seal it monthly, and let the diff tell you what moved.**

**The commands worth memorising:**

```bash
gh search repos --topic rust-cad --sort updated --limit 30
gh repo view <owner>/<repo> --json name,pushedAt,licenseInfo,stargazerCount
gh release list -R <owner>/<repo> -L 5
gh issue list -R <owner>/<repo> -s closed -L 10
```

**And one habit that beats all of them:** *clone it, build it, export a part, and re-import it somewhere else.* **Twenty minutes of that is worth a month of reading about it** — which is, in the end, the whole argument of this series of papers, applied to software: **measure first, as you build.**

---

**Soli Deo gloria.**

---

## 14. The strategy, compressed to a page

**If you read nothing else, read this.** Nine decisions, each with the evidence behind it in the sections above.

| # | Decision | Why | Where it comes from |
|---|---|---|---|
| 1 | **Do not write a kernel.** Consume OCCT (or Manifold for CSG) and wrap it. | twenty-five years of B-rep cannot be reproduced by a small team | §3.1, §3.2 |
| 2 | **Write the trust layer in Rust**: validators, gates, post-processors, services. | the compiler is the reviewer, and the verification stack is real | §4.1, §4.2 |
| 3 | **Own a corpus, not a feature.** Fifty real parts with predicates is the moat. | every competitor can wrap the same kernel | §11 G1 |
| 4 | **Expose capabilities over MCP**, one server per capability, JSON with a `gates` array. | the protocol decouples you from any model vendor | §8.1 |
| 5 | **Every verb gets `--json` and a nonzero exit code meaning gate-failed.** | an agent cannot read a GUI or a paragraph | §8.2 |
| 6 | **Gate interchange first.** STEP/3MF/DXF/Gerber round-trips through two independent tools. | interchange is where open CAD actually fails | §3.7, §3.8, §5.7, §11 G3 |
| 7 | **Copy the open-silicon ladder, do not invent one**: design → verify → route → tape out → a shuttle that accepts individuals. | it is the only complete open manufacturing chain that exists | §5.4 |
| 8 | **Treat Julia as the CAE front end, C++/Fortran as the back end, Rust as the glue and the eyes** (`rerun`). | physics is mature; agent-friendliness is not | §6 |
| 9 | **Kill the paper in twelve months if no gate rejected a real defect.** | a claim without a date is a mood | §12 |

**The one sentence that is the whole paper:** *the money in open CAD in 2027 is not in modelling geometry; it is in being able to prove that the geometry an agent produced is manufacturable.*

**And the one thing to do this week:** pick your three simplest real parts, write their gates as Rust assertions — watertight, volume, min wall — and watch which of the three you cannot even express. **That failure is the roadmap.**

---

## 15. Reading order, if you want an evening rather than a month

| Order | Read | Why first | Time |
|---|---|---|---|
| 1 | OCCT's data-exchange docs, the STEP mapping section | it defines what "interchange" means | 45 min |
| 2 | Manifold's README and its "guaranteed manifold" claim | the cleanest statement of a geometry invariant | 20 min |
| 3 | KiCad's IPC API introduction | the best existing example of an agent-driven EDA session | 30 min |
| 4 | Tiny Tapeout's onboarding page | the most complete open manufacturing ladder, in miniature | 20 min |
| 5 | Kani's and Verus's tutorials, one each | whether machine-checked geometry is real yet | 60 min |
| 6 | `rerun`'s examples | the agent's eyes | 20 min |
| 7 | FEniCSx's Poisson tutorial | what "describe the PDE" looks like | 40 min |

**After that evening you will know more about the 2027 state of open geometry than this paper does** — because you will have run it, and the paper has only remembered it.

**Soli Deo gloria.**
