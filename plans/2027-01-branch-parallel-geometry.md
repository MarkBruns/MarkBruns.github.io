# Branch-Parallel Geometry

**A paradigm for building manufacturable things — brackets, boards, houses, edible landscapes — with a multiplexed agent toolchain, text-first geometry, and Git as the design database**

**Mark Bruns · 2026-12-11 · a strategy paper, with the repo anatomy, the gates, and the twelve-week build**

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


## 0. The ask, restated exactly

Five requirements, and the paper is judged against them:

| # | The requirement | Where it is answered |
|---|---|---|
| 1 | **A paradigm that transcends OCCT** — not a better kernel, a different arrangement | §2, §3 |
| 2 | **A multiplexed agentic dev toolchain** (pi + herdr, or OpenCode, Neovim, VSCode) driving CAD | §7 |
| 3 | **Git-based multi-branch development** in the spirit of GitButler — several design variants in flight at once | §5, §6 |
| 4 | **Not a re-implementation of GitButler** — use existing tools, do not rebuild a Tauri/Svelte clone | §6.4 |
| 5 | **The output is manufacturable**: 3D-printable, buildable, a house, a residential site, an edible landscape | §8, §9, §10 |

**The honesty clause.** I cannot browse, so no repository, community or practitioner named below is verified. Every entry carries a tier: **A** confident, **B** confident-it-exists-verify-details, **C** the class is certain and the instance is a search target, **D** closed comparator. And one specific admission up front: **I cannot name devs who are verifiably running pi + herdr for CAD.** That is not modesty; it is the state of the evidence, and §13 gives the search pattern that would find them if they exist.

---

## 1. The short version

**The paradigm is: stop designing solids; start versioning variants.**

Geometry is not the source of truth. The source of truth is **a text program plus a constraint set plus a fabrication recipe**, from which any kernel can produce a solid and any machine can produce an artifact. Once that is true, four things become possible that are impossible today:

1. **Several variants live at once**, one per git branch or change, because branches are cheap and text merges.
2. **Agents work in parallel** in separate worktrees and separate panes, because there is no single binary file to lock.
3. **The merge decision is automated**, because the gate table — mass, DFM, interchange, cost — is a machine-readable diff.
4. **The output is manufacturable by construction**, because the artifact list (G-code, 3MF, cut list, planting schedule) is a *build output*, not a manual export step.

**The sentence that contains the whole paper:** *OCCT is a kernel; a kernel is a library; the paradigm lives one level above it, where variants are branched, gated, and fabricated.*

---

## 2. Why "beyond OCCT" cannot mean "a better kernel"

Every attempt to transcend OCCT by writing a better B-rep kernel has failed for the same structural reason, and the reason is worth stating precisely because it saves a decade.

| The claim | The reality |
|---|---|
| **"A modern kernel will be simpler"** | B-rep is not complex because OCCT is old; it is complex because *surfaces intersect in hard ways*, and fifty years of effort has gone into the special cases |
| **"Rust will make it safe"** | Rust removes a class of *memory* bugs; it does not remove a single class of *geometric* bug — self-intersection, tangency, tolerance |
| **"AI will generate the kernel"** | an LLM cannot produce a robust intersector by writing plausible code; robustness is an empirical property earned by fuzzing and case law |
| **"We only need CSG"** | true for some parts, false for the moment a drawing must be dimensioned, a fillet must be modelled, or a mould needs draft |
| **"We can drop exactness"** | until the assembly does not close, or the 0.02 mm tolerance stack fails at the last joint |

**So the correct move is the opposite one:** treat kernels as **interchangeable backends** behind a typed representation you control, and spend the effort where it is cheap and decisive — **on the layer that decides what to build, whether it is manufacturable, and which variant wins.**

**What actually transcends OCCT:**

| The surface | What it is today | What it becomes |
|---|---|---|
| **The model file** | a binary `.FCStd` / `.sldprt` / `.3dm` that cannot merge | **text**: code, constraints, recipes |
| **The variant** | a copy of a folder, "final_v3_REAL" | **a branch/change**, with a card and gates |
| **The decision** | a meeting, a rendered image, a preference | **a gate table** and a cost vector |
| **The output** | a manual export | **a signed build artifact** |
| **The collaboration** | one person in the kernel | **n agents in n worktrees**, one verifier |

---

## 3. The paradigm: Branch-Parallel Geometry (BPG)

Seven principles. Each is a decision, and each has a failure it prevents.

| # | Principle | What it means in practice | The failure it prevents |
|---|---|---|---|
| **1** | **Text is the model** | the part is a program (Rust DSL, Python code-CAD, TOML recipe) and the STEP/3MF is a build output | unmergeable files, and "who has the latest" |
| **2** | **Kernel pluralism** | one typed operation set, several backends (Manifold, Truck, OCCT, SDF, IFC) | betting the project on one library's licence or health |
| **3** | **A variant is a branch** | every alternative is a git branch or `jj` change, named for the *hypothesis* it tests | the `final_2/` folder taxonomy |
| **4** | **Gates decide, not opinions** | merge requires a green gate table: solid validity, DFM rules, interchange, cost | the aesthetic argument that ships an unmakeable part |
| **5** | **Artifacts are build outputs** | G-code, 3MF, DXF, IFC, cut lists, plant schedules are produced by CI, signed and versioned | the export step that is never repeated identically |
| **6** | **Agents work in worktrees, humans work in panes** | one agent = one worktree = one branch = one herdr workspace | two agents editing one file |
| **7** | **Every branch ends in a card or is deleted** | a one-page variant card: what changed, what it cost, what it won | variant explosion, the design equivalent of a hoard |

### 3.1 The unit of work is not the part; it is the comparison

The reason CAD is slow is not that solids are hard to draw. It is that **the comparison between two candidate designs costs a week**: model both, render both, argue, order material, discover the DFM problem.

BPG reduces the comparison to a table:

| Variant | Mass | Print time | Material cost | DFM violations | Interchange | Verdict |
|---|---|---|---|---|---|---|
| `v1-thin-wall` | 212 g | 6 h 10 | $4.10 | 1 (wall 0.9 mm) | OK | **reject** |
| `v2-ribbed` | 268 g | 7 h 05 | $5.20 | 0 | OK | **keep** |
| `v3-printed-orientation` | 268 g | 5 h 20 | $5.20 | 0 | OK | **winner** |

**That table is the paradigm.** Everything below is the machinery that produces it automatically.

### 3.2 A worked variant card

The card is one page, it lives in the branch as `CARD.md`, and it is the only prose a design branch is allowed to contain.

```markdown
# v2-ribbed — remove the 0.9 mm wall violation without adding mass

**Hypothesis.** Two 2 mm ribs behind the mounting face raise the effective wall to 1.4 mm,
at a cost of under 60 g and under 60 minutes of print time.

**Parent.** v1-thin-wall (mass 212 g, 1 DFM violation)

**What changed.** `model.rs`: added `rib(x, y, 2.0, 14.0)` twice; `variant.toml`: min_wall 1.2.

**What the gates say.** mass 268 g (+56), print 425 min (+55), DFM 0 violations (−1),
STEP round trip OK, cost $5.20 (+$1.10).

**What it costs.** 60 g, one hour, $1.10 — and the part now prints on the small machine.

**What would kill it.** A rib that obstructs the cable channel, or a print time over 480 minutes.

**Verdict.** keep → promote.
```

**Why the card is not bureaucracy:** it is the **only artifact that survives a prune**, and it is what turns a branch from a private experiment into evidence. Six months later, the card is the reason you remember why the ribs are there — which is the same argument the training papers make for the six numbers.

**And the discipline that goes with it:** *a branch without a card cannot be compared, and therefore cannot be promoted.* The card is the merge request; the gate table is the review.

---

## 4. The source of truth: three grades of "text"

Not all text is equal, and the choice decides how well Git can help you.

| Grade | What the model is | Merges well? | Agent-friendly? | Examples |
|---|---|---|---|---|
| **A. Code-CAD** | a program that constructs geometry | **yes**, line by line | **yes**, it is normal code | CadQuery/build123d (Python), Truck/Fornjot (Rust), OpenSCAD (its own language), libfive (Scheme) |
| **B. Parametric IR** | a typed feature graph (JSON/TOML) evaluated by a kernel | yes, structurally | yes, with a schema | your own schema; **this is the grade worth inventing** |
| **C. Native kernel file** | binary/document format | **no** | no | OCCT `.brep`/`.FCStd`, proprietary formats |

**The rule:** *if a model cannot be diffed in a terminal, it cannot be branched, gated, or delegated.* Grade C files are **build artifacts**, and they belong in the artifact store (§5.2), not in the design history.

### 4.1 The typed operation set (the "geometry IR" worth building)

Twenty operations are enough for brackets, boards, houses and beds. If your IR has these, any backend can execute it and any agent can reason about it:

```
sketch(plane, [point|line|arc|circle|spline])
constrain(sketch, [coincident|parallel|perpendicular|tangent|distance|angle|radius|equal])
extrude(sketch, dist, draft?)     revolve(sketch, axis, angle)
sweep(profile, path)              loft([sketch])
boolean(op, solid, solid)         fillet(edge, r)      chamfer(edge, d)
shell(solid, t)                   offset(solid, d)
place(solid, transform)           mirror(solid, plane)  pattern(solid, dir, n, gap)
import(format, path)              export(format)        validate()
```

**Why this list and not a bigger one:** every item is (a) expressible in every backend, (b) checkable by a predicate, and (c) something an LLM has seen a million times. **A smaller IR is a stronger paradigm**, because a backend that cannot do `loft` is still usable for a bracket.

### 4.2 A recipe, not just a shape

For manufacturability, the model needs a **process block** beside the geometry — the thing CAD applications keep in a human's head:

```toml
# bracket.variant.toml
[variant]
name        = "v2-ribbed"
hypothesis  = "two ribs remove the 0.9 mm wall violation without adding mass"
parent      = "v1-thin-wall"

[geometry]
source      = "src/bracket.rs"      # or .py, or model.toml
backend     = "manifold"            # manifold | truck | occt | sdf

[process]
kind        = "fff"                 # fff | cnc3 | sheet | mould | pcb | print-house | planting
material    = "PETG"
nozzle      = 0.4
min_wall    = 1.2                   # mm
min_feature = 0.8
overhang    = 50                    # degrees
tolerance   = 0.2

[gates]
mass_kg       = [0.20, 0.32]        # allowed range
print_minutes = [0, 480]
cost_usd      = [0, 6.00]
dfm_violations= 0
interchange   = ["step", "3mf"]
```

**This file is the diffable unit.** It merges, it reviews, it branches, and it is the reason `git log` becomes a design history rather than a list of saves.

---

## 5. Git as the design database

### 5.1 What lives in the repo

```
repo/
  variants/            # one directory per candidate, one branch per candidate
    v1-thin-wall/      { model.rs | model.py, bracket.variant.toml }
    v2-ribbed/
    v3-printed-orientation/
  lib/                 # shared IR, ops, gates, backends
    ir/                # the typed operation set
    backends/          # manifold.rs, truck.rs, occt.rs, sdf.rs, ifc.rs
    gates/             # solid.rs, dfm.rs, interchange.rs, cost.rs
  corpus/              # the 50-part gate corpus (§8.1)
    parts/*.toml
    golden/*.json      # mass, hashes, gate results
  out/                 # BUILD ARTIFACTS — never hand-edited, never merged
    v2-ribbed/{step,3mf,gcode,cutlist.csv,drawing.pdf}
  ci/                  # the pipeline that produces out/ and signs it
```

**The invariant that makes the whole thing work:** *`out/` is derived, `variants/` is authored, `lib/` is shared, `corpus/` is the law.* A repo where `out/` is committed thoughtfully is reproducible; a repo where it is committed carelessly is a landfill.

### 5.2 Binaries: what to do with STEP, meshes, point clouds, models

| Artifact type | Size | Tool | Rule |
|---|---|---|---|
| **STEP/3MF/G-code** | KB–MB | git + `out/` regeneration | regenerate, do not version |
| **Meshes, scans, photos** | 10 MB–10 GB | **DVC**, `git-annex`, or `git-lfs` **[A/B]** | pointer in git, blob in store |
| **Site point clouds (drone/photogrammetry)** | GB | annex or object store + hash | the hash is the version |
| **House model (IFC)** | MB | git, with a *textual* source that generates it | IFC is an artifact, not the source |
| **Planting plan** | KB | git | it is a table; it merges beautifully |

**The rule of thumb:** *if it is under a megabyte and human-readable, git it. If it is over, hash it and store it elsewhere.* **DVC** and `git-annex` exist precisely for this; both are Tier B for your purposes, both are older than the problem and still the answer.

### 5.3 Why binary CAD files break branch-parallel work

This is the technical heart of the argument, and it is the reason GitButler's model does not transfer directly:

| Feature | Code | Binary CAD |
|---|---|---|
| **Hunk-level staging** | yes, a diff of lines | **no** — a save rewrites the document |
| **Virtual branches** | yes, hunks assigned to branches in one worktree | no — you cannot split a solid between two branches |
| **Merge** | three-way, textual | "keep mine" / "keep yours" |
| **Review** | a diff | a screenshot |
| **Rebase** | automatic | meaningless |

**So the paradigm must produce text, or the tooling cannot help.** GitButler's *insight* — many branches in flight, staged hunk by hunk — is correct; its *mechanism* requires a text substrate. **Give it one and you get the whole model. Fail to, and you get `final_v3_use_this_one`.**

---

## 6. Multi-branch mechanics: four tools, ranked for geometry work

### 6.1 The comparison

| Tool | Model | Fit for variant exploration | Tier |
|---|---|---|---|
| **`git worktree`** | several working trees from one repo, each on a branch | **excellent** — the boring, universal answer; one directory per variant, no stashing, no copying | A |
| **Jujutsu (`jj`)** | every edit is a commit; changes are mutable; revsets; first-class conflict handling | **excellent** — the best model for "try, abandon, rebase whole variants" | A |
| **`git-branchless`** | stacked commits, undo, rewrite | **good** — the power tool for stacked variants | B |
| **GitButler** | virtual branches: hunks assigned to branches in one worktree | **good for the code, not for the solids** — use it for `lib/` and `corpus/`, not for `out/` | B |
| **Sapling** | Meta's scalable SCM | overkill for one machine | B |
| **Graphite / stacked-PR SaaS** | review-centric stacking | unnecessary without a team | D |

### 6.2 The recommendation

**Use `git worktree` as the backbone and `jj` as the optional power layer.** One worktree per variant:

```bash
git worktree add ../bpg-v2-ribbed -b v2-ribbed
git worktree add ../bpg-v3-orientation -b v3-orientation
```

**Why this and not GitButler's virtual branches:** a variant is not a *hunk* of a file. It is **a whole model with its own parameter block, its own hypothesis, and its own gate results.** Worktrees map one-to-one onto what a variant actually is, and they require no new software, no new mental model, and no Rust/Tauri application.

**Where GitButler (or `jj`) earns its place:** in `lib/` and `corpus/`, where the work *is* line-level — a new gate, a fixed backend, a corpus entry. **That is the honest division: virtual branches for the shared library, worktrees for the variants.**

### 6.3 The naming law

A branch name is a hypothesis, not a version:

| Bad | Good |
|---|---|
| `final`, `final2`, `use-this-one` | `v2-ribbed-for-dfm` |
| `test` | `v4-sheet-flat-from-3d` |
| `backup` | `v5-print-in-place-hinge` |

**The branch name is the first sentence of the variant card**, and a man who cannot name the hypothesis has not formed one.

### 6.4 What not to build

| Do not build | Why |
|---|---|
| a Tauri/Svelte GitButler clone for CAD | you would be re-implementing a solved UI problem to avoid a solvable data problem |
| a custom SCM | Git already has worktrees, and `jj` already has mutable history |
| a bespoke variant dashboard | the gate table in `out/variants.json` is the dashboard |
| an agent orchestration framework | herdr workspaces + worktrees + a shell script is the orchestration |
| a "CAD IDE" | the editor is VSCode/Neovim/OpenCode; the CAD is a CLI |

---

## 7. The agent topology: one variant, one worktree, one pane, one verifier

### 7.1 The layout

| Element | What it is | Why |
|---|---|---|
| **Branch** | the variant | the unit of comparison |
| **Worktree** | one directory per branch | no stashing, no copying, no "which folder is live" |
| **herdr workspace** | one per variant, named for the hypothesis | spatial memory: the pane is the variant |
| **Pane 1** | the agent, in the worktree | it edits `variants/<v>/` and nothing else |
| **Pane 2** | the gate runner (`bpg gate --watch`) | the verdict, continuously |
| **Pane 3** | the verifier agent or the human | the agent that only attacks |
| **Pane 4 (optional)** | `rerun` viewer or a render | the eyes |

**The rule that makes parallelism safe:** *agents may write only inside their own variant directory and inside `lib/` never.* A variant that needs a library change opens a change against `lib/` on its own branch, and the merge queue serialises it.

### 7.2 The commands, concretely

```bash
# one-time: repo with the paradigm baked in
cargo new --lib bpg   # or: uv init, if the gates are Python
git switch -c main

# a new variant, with its own worktree, workspace and agent
V=v2-ribbed
git worktree add ../bpg-$V -b $V
herdr workspace create --label "$V"     # herdr 0.9.x: create, then rename/use
herdr pane run <pane> "cd ../bpg-$V && bpg watch"
# agent in pane 1, in the worktree, told: edit only variants/$V/

# the verdict
bpg gate ../bpg-$V --json | jq '.verdict, .gates[] | select(.ok==false)'
```

**The `bpg` CLI is the whole product surface:** `new`, `gate`, `build`, `compare`, `promote`, `prune`. **Six verbs.** If it needs seven, the paradigm is leaking.

### 7.3 The toolchain, ranked honestly

| Stack | Fit | Notes |
|---|---|---|
| **pi + herdr + git worktrees** | **best fit** | pi as the agent, herdr as the spatial multiplexer, worktrees as the isolation; the variant is a workspace, the gate is a pane |
| **OpenCode + tmux/zellij** | very good | same topology, different multiplexer; `opencode` in a pane per worktree **[B]** |
| **Neovim + :terminal + `jj`** | good | one buffer per variant, `:w` as the gate trigger; the smallest footprint |
| **VSCode + multi-root workspace** | good for the shared library | multi-root can hold several worktrees; weaker for "variant as pane" |
| **A closed-model CLI in a pane** | **refused** | the topology does not care, and this repository does: closed weights do no work here — [the position paper](2027-01-open-weight-position.md) |

**The point is not the brand. The point is the mapping:** *variant = branch = worktree = workspace = pane*. **Any toolchain that gives you that mapping works; any that does not will produce a `final_v3` folder.**

### 7.5 The spawn script: one command, one variant

The orchestration is a shell script, not a framework. `bin/spawn <variant>` is thirty lines:

```bash
#!/usr/bin/env bash
set -euo pipefail
V=${1:?usage: spawn <variant>}
WT="../bpg-$V"

git worktree add "$WT" -b "$V" || git worktree add "$WT" "$V"
cp templates/CARD.md "$WT/CARD.md"

# one workspace per variant, named for the hypothesis
WS=$(herdr workspace create --label "$V" --json | jq -r '.result.workspace.workspace_id')
P1=$(herdr pane list --workspace "$WS" --json | jq -r '.result.panes[0].pane_id')

# pane 1: the watcher (gates on save)
herdr pane run "$P1" "cd $WT && bpg watch"

# pane 2: the agent, confined to the variant directory
P2=$(herdr pane split --current --direction right --cwd "$WT" --no-focus --json | jq -r '.result.pane.pane_id')
herdr pane run "$P2" "cd $WT && pi 'edit only variants/$V/; run bpg gate before proposing'"

# pane 3: the verifier, which may only add tests, never edits models
P3=$(herdr pane split "$P2" --direction down --cwd "$WT" --no-focus --json | jq -r '.result.pane.pane_id')
herdr pane run "$P3" "cd $WT && bpg verify --agent"

echo "variant $V: workspace $WS, panes $P1 $P2 $P3"
```

**Three details in that script are the whole design:**

1. **`--no-focus`** — the human keeps the cursor; agents work in the background and report.
2. **The agent is told where it may write**, in its prompt and by the worktree boundary. Enforcement is structural, not polite.
3. **The verifier cannot edit models.** Its authority is over `lib/gates/` and `corpus/` only, which is what makes a second agent safe rather than a second source of conflict.

**And the teardown:** `bin/prune` deletes branches whose cards say `reject`, archives their gate tables into `out/archive/`, and removes the worktree. **A variant that loses is evidence, not waste** — the gate table is the finding.

### 7.4 The verifier, which is the real role of a second agent

| Agent | Its only job | Its only output |
|---|---|---|
| **builder** | produce a variant that passes the gates | a diff + a gate table |
| **verifier** | find a gate that is too weak, or a model that passes but should not | a failing test, or a new predicate |
| **reader** | summarise five variants into one page | the comparison table |

**The pattern from the training papers, applied here:** *n − 1 agents watch 1 agent*, and the verifier's authority is that it **cannot change the model — only the gates.** That asymmetry is what makes parallel agents safe rather than chaotic.

---

## 8. The gates: six predicates that decide everything

### 8.1 Geometry validity (the floor)

| Predicate | How | Why it is non-negotiable |
|---|---|---|
| **Watertight** | edge-manifold check; every edge has exactly two faces | a non-watertight solid is not a solid |
| **Self-intersection free** | triangle/triangle or B-rep intersection test | slicers and CAM both lie about this |
| **Volume and mass** | compute, compare to golden within 0.5% | catches silent kernel drift |
| **Bounding box / centring** | compare to the recipe | catches unit errors, the oldest bug in CAD |
| **Normals and winding** | consistent orientation | the difference between a part and a void |
| **Degenerate features** | zero-length edges, tiny faces | the seeds of every downstream failure |

### 8.2 Manufacturability, per process

| Process | The predicates | The tool that can check it |
|---|---|---|
| **FFF printing** | min wall ≥ 2× nozzle, overhang ≤ limit, bridges, support need, print time, material mass | your own rule engine over the mesh; slicer CLI for time/cost **[B]** |
| **SLA** | min feature, drain holes, suction areas | rule engine + slicer |
| **CNC 3-axis** | tool access from +Z, min internal radius ≥ tool radius, depth/diameter, fixturing, stock | `parry` for clearance; CAM simulation for the rest |
| **Turning** | revolve-only features, chuck clearance, tool clearance | rule engine |
| **Sheet metal** | bend radius ≥ thickness, bend relief, K-factor, flat-pattern round trip | DXF + a bend calculator with property tests |
| **Moulding** | draft ≥ 1–2°, uniform wall, no undercuts, gate location, sink risk | the biggest open gap in open DFM |
| **PCB** | annular ring, clearance, layer count, drill, solder mask | KiCad DRC or `gerbonara` |
| **House (flat-pack)** | sheet yield, joint tolerance, fastener count, span limits, cut-list completeness | cut-list optimiser + span tables |
| **Planting** | mature spacing, sun/shade, water budget, harvest calendar, species compatibility | GIS + crop models (§10) |

**The strategic finding of this paper, stated as a claim to test:** *the DFM rule sets that matter are not published in machine-readable form anywhere.*

### 8.4 Gate authority: who is allowed to change what

Parallel agents fail when two of them can move the same goalpost. The fix is a division of authority, and it is the single most important sentence in §7.

| Artefact | Builder may change | Verifier may change | Human only |
|---|---|---|---|
| **`variants/*/model.*`** | yes | **no** | — |
| **`variants/*/variant.toml`** | yes, except `[gates]` | no | — |
| **`variants/*/CARD.md`** | yes | annotate | approve |
| **`lib/ir/`** | via a change branch | no | approve |
| **`lib/gates/`** | **no** | **yes** | approve |
| **`corpus/parts/`** | **no** | **yes** | approve |
| **merge to `main`** | no | no | **yes** |

**The asymmetry, stated plainly:** *the builder's job is to satisfy the gate; the verifier's job is to make the gate harder.* A verifier that can edit the model will relax it to pass; a builder that can edit the gate will do the same. **Separating them is what allows two agents to run at once without a referee.**

**The strategic finding of this paper, stated as a claim to test:** *the DFM rule sets that matter are not published in machine-readable form anywhere.* They exist in handbooks, in vendors' heads, and in trial and error. **Whoever converts them into predicates owns the gate**, and the gate is the thing that makes agent-generated geometry usable — which is why §8.2 is longer than §3.

### 8.3 Interchange and provenance

| Gate | What it proves |
|---|---|
| **STEP round trip** | the model survives contact with a factory |
| **3MF validity** | the print pipeline will accept it |
| **DXF/IFC conformance** | the drawing or building model opens elsewhere |
| **Artifact manifest** | every output is hashed, signed, and traceable to a commit |
| **Reproducibility** | a clean clone + `bpg build` produces byte-identical artifacts |

**The provenance line:** *a STEP file without a commit hash is an orphan.* Every artifact carries `{commit, variant, gate_table_hash, toolchain_version}` in its header or sidecar.

---

## 9. The first domain: houses and residential construction

A house is not a bigger bracket. It is a **regulatory artifact with an assembly inside it**, and the paradigm has to accommodate the regulator or it dies at the permit desk.

### 9.1 The stack that already exists

| Layer | The open tool | What it is for | Tier |
|---|---|---|---|
| **BIM interchange** | **IFC** (ISO 16739), **IfcOpenShell** (Python/C++), **Bonsai** (formerly BlenderBIM) | the model that a building official can read | A |
| **Authoring** | **Bonsai** in Blender; **FreeCAD's BIM workbench** | geometry + properties + drawings | A/B |
| **Data exchange** | **Speckle** | versioned object streams between tools | B |
| **Computational design** | **COMPAS** (ETH), **Topologic** (spatial topology) | the "code-CAD" of buildings | A/B |
| **Structural analysis** | **OpenSees / OpenSeesPy** | the frame that must not fall down | A |
| **Energy and daylight** | **EnergyPlus**, **Radiance**, **Ladybug/Honeybee** | the code compliance numbers | A |
| **Site and terrain** | **QGIS**, **GDAL**, **PROJ**, **Shapely** | the lot, the slope, the setbacks | A |
| **Capture** | **OpenDroneMap**, **Meshroom/COLMAP**, LiDAR | as-built and existing conditions | A |
| **Open housing systems** | **WikiHouse**, **Open Source Ecology** | the flat-pack precedent: a house as a cut list | A/B |

### 9.2 The house as a BPG repo

```
house/
  variants/
    v1-flat-pack-wikihouse/     # the precedent: CNC plywood, bolted
    v2-stick-frame-2x6/
    v3-print-wall-panel/
  lib/
    ir/                         # walls, openings, roof planes, MEP chases
    backends/ifc.rs  dxf.rs  cutlist.rs
    gates/  structural.rs  energy.rs  code.rs  cutlist.rs
  corpus/
    details/*.toml              # wall-to-floor, window head, footing
  out/
    v2/{model.ifc, drawings.pdf, cutlist.csv, takeoff.csv}
```

**The gates for a house, and they are the whole business case:**

| Gate | The predicate | Why it decides the project |
|---|---|---|
| **Code** | setbacks, height, egress, R-values, stair geometry | a beautiful model that fails egress is a drawing |
| **Structure** | span tables or OpenSees; deflection limits | the one gate that cannot be "iterated" after the fact |
| **Cut list** | every sheet, every part, sheet yield ≥ 85% | the difference between a design and a pile of plywood |
| **Thermal** | envelope numbers via EnergyPlus | the customer's monthly cost |
| **Cost** | takeoff × local prices | the only gate the client actually reads |
| **Buildability** | fastener count, part count, tool list, tolerance stack | the reason flat-pack wins |

**The precedent worth studying, and copying:** **WikiHouse** treats a house as *a file that a CNC shop cuts* — a flat-pack system with published joints, designed so that the drawing set, the cut list and the assembly instructions are the same artifact. **[B: verify the current tooling and licence]** **Open Source Ecology** does the same for the machines that build. **BPG is that idea with git branches and automated gates.**

### 9.3 The residential site, not just the building

| Layer | The open stack | The gate |
|---|---|---|
| **Parcel and zoning** | QGIS + parcel data + PROJ | setbacks, coverage, height |
| **Grading and drainage** | DEM + `richdem`/GDAL + your own solver | water leaves the lot without eroding it |
| **Access and utilities** | OSM data, QGIS | the driveway that a truck can use |
| **Planting** | §10 | the edible system that survives the winter |

---

## 10. The second domain: edible landscaping

This is where the paradigm is *easiest*, because a landscape is already a set of tables: species, spacing, sun, water, harvest. **It is CAD without the kernel problem.**

| Layer | The open tool | What it gives | Tier |
|---|---|---|---|
| **Site model** | QGIS + GDAL + PROJ; drone capture (OpenDroneMap) | terrain, aspect, existing trees, hydrology | A |
| **Design surface** | Blender + Geometry Nodes; QGIS print layouts | the planting plan as a *generated* drawing | A |
| **Species database** | **i-Tree** (USFS), state extension lists, **Open Source Seed Initiative** | mature size, sun, water, hardiness | A/B |
| **Agro-ecology models** | **APSIM**, **DSSAT**, **PCSE** | yield under a soil/climate scenario | A/B |
| **Irrigation** | **pyfao56** (FAO-56 ET), soil water balance | water budget in mm/week | B |
| **Farm records** | **farmOS** | the log that makes a plan a practice | A |
| **Soil** | SoilGrids / gSSURGO, your own tests | the constraint nobody can design around | A |

**The planting plan as a recipe — and it merges like a charm:**

```toml
[plan]
name = "v3-edible-perimeter"
hypothesis = "hazelnut + apple guild reduces mowing to zero and yields 120 kg by year 6"

[[plant]]
species = "Corylus americana"; role = "nut"; x = 4.0; y = 1.5; mature_r = 2.5
[[plant]]
species = "Malus domestica";   role = "fruit"; x = 9.0; y = 2.0; mature_r = 2.0
[[plant]]
species = "Amelanchier alnifolia"; role = "early fruit"; x = 12.5; y = 3.0; mature_r = 1.5

[gates]
sun_hours_min   = 6
spacing_ok      = true        # mature radii must not overlap by more than 10%
water_mm_week   = [15, 30]
hardiness_zone  = "4b"
harvest_weeks   = 14          # distinct weeks with something ripe
```

**The gates that make it a design rather than a wish:**

| Gate | Predicate | Why it matters |
|---|---|---|
| **Spacing** | mature radii do not overlap > 10% | the mistake everyone makes in year one |
| **Sun** | each plant ≥ its minimum hours (ray-cast the site model) | the reason a sunny plan fails in year four |
| **Water** | mm/week within the species band and the well's capacity | the constraint that actually binds in NW Iowa |
| **Hardiness** | zone ≤ local | the winter that kills the plan |
| **Harvest spread** | ≥ N distinct weeks with ripe food | the difference between a garden and a glut |
| **Maintenance** | hours/week estimate ≤ budget | the reason edible landscapes become grass again |
| **Yield** | kg/m² estimate against the target | the only number that justifies the labour |

**The insight that ties this domain to the paradigm:** *an edible landscape is a slow CAD model whose kernel is biology, whose tolerances are years, and whose gates are the only thing that distinguishes a plan from a mood.* **The tooling is the same; the clock is different.**

---

## 11. The pipeline: what CI does, and what it signs

| Stage | Job | Output | Failure means |
|---|---|---|---|
| **1. build** | evaluate the IR with each declared backend | solids + meshes | the model does not compile |
| **2. geometry gates** | watertight, volume, bounding box, degenerates | `gates.geometry.json` | the solid is not a solid |
| **3. process gates** | DFM rules for the declared process | `gates.dfm.json` | it cannot be made |
| **4. artifact build** | STEP/3MF/DXF/G-code/IFC/CSV | `out/<variant>/*` | the export is broken |
| **5. interchange** | round-trip via a *second* tool | `gates.interchange.json` | it will not open elsewhere |
| **6. cost** | material, machine time, labour | `cost.json` | it is unaffordable |
| **7. compare** | the variant table against its parent | `out/variants.json` | it did not beat anything |
| **8. sign** | hash + commit + toolchain version | `manifest.json` | provenance is lost |

**The one rule for CI:** *no artifact without a gate table, and no gate table without a commit.* A STEP file whose manifest is missing is an untraceable object, and untraceable objects are how a workshop loses a week.

### 11.1 The comparison table as the deliverable

```json
{
  "variant": "v2-ribbed",
  "parent": "v1-thin-wall",
  "commit": "a1b2c3d",
  "gates": {"geometry": "pass", "dfm": "pass", "interchange": "pass", "cost": "pass"},
  "metrics": {"mass_g": 268, "print_min": 425, "cost_usd": 5.20, "wall_min_mm": 1.4},
  "delta_vs_parent": {"mass_g": +56, "print_min": +55, "violations": -1},
  "verdict": "keep"
}
```

**That JSON is the diff a human reads**, and the reason the paradigm is not a file format but a *conversation with a machine*.

---

## 12. The twelve-week build, dated

Starting Monday 2027-01-04, one artifact a week, each week's gate is the *next* week's substrate.

| Weeks | What is built | The gate that proves it | Done when |
|---|---|---|---|
| **1–2** | the repo skeleton: `lib/ir`, one backend (Manifold), `bpg new/gate/build` | one bracket, watertight, mass within 0.5% of golden | `bpg gate` returns pass on a real part |
| **3–4** | the corpus: 20 parts, three processes (fff, cnc3, sheet) | mass/volume/DFM predicates for all 20 | 20/20 pass, and two deliberately broken parts fail |
| **5** | `bpg compare` and the variant table | three variants of one bracket | a table with mass, cost, time, violations |
| **6** | worktree + herdr workspace automation | five branches live at once, five panes | two agents edit two variants without collision |
| **7** | the verifier agent and the merge queue | a variant that passes geometry but fails DFM is blocked | the verifier found a weak gate |
| **8** | a second backend (Truck or OCCT) | the same IR renders through both | mass agrees within 1% across backends |
| **9** | interchange gates | STEP/3MF/DXF round trips through two tools | the conformance matrix is green |
| **10** | the house slice: one wall detail as IFC + cut list | IFC opens in Bonsai, cut list sums to the model | a detail a builder could cut |
| **11** | the planting slice: one guild as a recipe + plan drawing | all seven gates on §10 | a plan with a harvest calendar |
| **12** | the promotion run: one variant per domain promoted to `main` | full pipeline, signed manifests | three manufacturable artifacts from one repo |

**The failure that would end the paradigm honestly:** if week 6 produces colliding agents, or week 10 produces an IFC that a builder cannot use, **the paradigm is a diagram and should be retired** — the same standard the training papers hold themselves to.

---

## 13. Who to watch, and how to find them (since I cannot name them)

**The honest position:** I cannot verify that any specific developer is running pi + herdr + Git worktrees for CAD. What I can do is give you the **search pattern that finds them**, and the **communities where the pattern appears first**.

### 13.1 Search patterns that find the practitioners

| Search | Where | What it finds |
|---|---|---|
| `"worktree" "agent" cad`, `"git worktree" "claude"` | GitHub code search, Lobsters, HN | the agent-per-worktree pattern appearing in real repos |
| `topic:cad topic:rust pushed:>2025-06-01` | GitHub | the Rust CAD frontier |
| `"mcp" "cad"`, `"mcp" "openscad"`, `"mcp" "kicad"` | GitHub, and the MCP server list | agents driving geometry today |
| `"text-to-cad"`, `"cadquery" agent` | GitHub, arXiv | the generation research and its wrappers |
| `"parametric" "toml" cad`, `"model as code"` | code search | the text-first camp, which is your camp |
| `"gitbutler" cad`, `"jj" "cad"` | search + the jj/GitButler communities | whether anyone has tried virtual branches on geometry |
| `"variant" "dfm" "rule"`, `"design for manufacturing" rules json` | code search | **the gate corpus that would be the real prize** |
| `wikihouse`, `"flat pack" parametric`, `"open building"` | GitHub, wikihouse.cc | the housing precedent's current tooling |

### 13.2 Communities where the pattern appears first

| Community | Why it is the right room | Tier |
|---|---|---|
| **Rust CAD kernels** (Truck, Fornjot Matrix/Discord) | the people actually writing geometry in Rust | B |
| **CadQuery / build123d** (Discord + GitHub discussions) | code-CAD practitioners, the largest text-first camp | A |
| **KiCad dev + IPC API** | the only scriptable EDA, and the model for an agent-driven session | A |
| **OpenROAD / Tiny Tapeout** | the only complete open manufacturing ladder; watch how they gate | A |
| **Bonsai / IfcOpenShell / Speckle** | houses as data, and the people who do it daily | A/B |
| **COMPAS / Topologic** | computational building design as code | B |
| **farmOS / QGIS / APSIM** | the landscape-as-tables camp | A/B |
| **jj and GitButler communities** | branch models, and whether anyone has done geometry | B |
| **MCP server authors** | the plumbing an agent needs | B |
| **Hackaday + OSHWA** | the people who actually build, and their failure logs | A |

### 13.3 The three questions that identify a real practitioner

Ask these in any of the rooms above, and the answers will sort the tourists from the builders:

1. **"How do you diff a solid?"** — the answer reveals whether they are text-first.
2. **"What is your gate, and what did it reject last month?"** — the answer reveals whether they measure.
3. **"What stops your agents colliding?"** — the answer reveals whether they are running one agent in a GUI or n agents in a topology.

**A man who cannot answer the second question has no gate; a man who cannot answer the third has no paradigm.**

---

## 14. The failure modes, named before they happen

| Failure | What it looks like | The fix |
|---|---|---|
| **Variant explosion** | 40 branches, none promoted | the variant card and the Friday prune: a branch without a card dies |
| **Gate fatigue** | CI takes 40 minutes, so nobody runs it | nextest, incremental gates, a fast lane for geometry and a slow lane for interchange |
| **Binary churn** | `out/` in git, 2 GB of history | artifacts are built, not committed; DVC for the big blobs |
| **Agent collision** | two agents edit one file | worktree per agent, and `lib/` behind a merge queue |
| **The CSV illusion** | a cut list that does not sum to the model | the cut-list gate is a *predicate*, not a spreadsheet |
| **The IFC theatre** | a model that opens but cannot be built | the buildability gate: fasteners, part count, tolerance stack |
| **The landscape that reverts** | a beautiful plan, mowed by year three | the maintenance-hours gate |
| **The paradigm becoming the hobby** | a week spent on `bpg`'s CLI flags | six verbs, no seventh |

---

## 15. Conclusion

**The ask was for something beyond OCCT. The answer is that nothing beyond OCCT exists at the kernel layer, and everything beyond it exists one layer up.**

BPG is that layer, and it is made of unfashionable parts: **text as the model**, **a small typed operation set**, **a permissive kernel behind it**, **a git worktree per variant**, **an agent per worktree and a verifier per merge**, and **a gate table that decides instead of a meeting.** The kernel is a backend; the branch is the design; the artifact is a build output; the comparison is the product.

Three sentences carry it. **If the model cannot be diffed in a terminal, it cannot be branched, gated, or delegated.** **The corpus is the moat, because anyone can wrap the same kernel and nobody else has your fifty gated parts.** And **a branch without a card is a hoard** — the design equivalent of the rule that has governed every other paper in this series.

And the sentence that keeps it honest: *the paradigm is not proven until week six produces two agents that do not collide and week ten produces an IFC that a builder can cut.* **Until then it is a diagram, and diagrams are cheap.**

**Soli Deo gloria.**

---

## Reading, with tiers

**Tier A — the substrate you will actually consume**

- OCCT (kernel, LGPL-with-exception); Manifold (CSG, Apache-2.0); STEPcode (NIST, interchange oracle); IfcOpenShell and Bonsai (IFC authoring); Speckle; COMPAS; Topologic; OpenSees/OpenSeesPy; EnergyPlus; Radiance; Ladybug/Honeybee; QGIS/GDAL/PROJ/Shapely; OpenDroneMap; Meshroom/COLMAP; farmOS; i-Tree; APSIM/PCSE; pyfao56; WikiHouse (flat-pack housing); Open Source Ecology.
- Git worktrees; Jujutsu (`jj`); `git-branchless`; DVC / `git-annex` / `git-lfs`.

**Tier B — verify before depending**

- Truck, Fornjot, `opencascade-rs`, `ruststep`, libfive, `dxf`; KiCad's IPC API and its Python client; tscircuit; Yosys/nextpnr/OpenROAD/OpenLane/Tiny Tapeout (verify current flow scripts); Veryl, Spade, `rhdl`, Calyx; MFEM, deal.II, CalculiX, SU2, Elmer, MOOSE; Ferrite.jl, Gridap.jl, Trixi.jl, TopOpt.jl; Gmsh, fTetWild; `faer`, `parry`/`rapier`, `rerun`; Buck2, Nix; GitButler; Sapling.
- `rmcp` (Rust MCP SDK); OpenCode; pi.dev's own docs.

**Tier C — the class is certain, the instance is a search target**

- generative B-rep research (BrepGen, DeepCAD, SkexGen, Text2CAD, CAD-Coder and successors); "CAD code verification" work; learned place-and-route; DFM rule engines published as machine-readable sets; the specific developers running pi + herdr for CAD.

**Tier D — closed comparators, read not depended on**

- Zoo, Backflip, Adam, vendor generative CAD features, Graphite-style stacked-PR SaaS.
