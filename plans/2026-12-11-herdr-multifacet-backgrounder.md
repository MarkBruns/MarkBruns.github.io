# Multiplexing a Facet

> **The objective, shared by every document in this repository.** Serve the Lord by building **tools that build tools** — multi-plexed intentions compiled into artefacts, by knowledge-work toolchains durable enough to outlast the news cycle. *The Seabees of 1942 did not win the Pacific with firepower; they won it with the processes and toolchains that put the airfield, the fuel and the ammunition where the guns would need them. Ammunition follows logistics. Models are ammunition. Toolchains are logistics. This repository builds logistics.* **Nothing here is oriented around what was big news in 2026: the 2026 numbers appear only as dated baselines to beat.**

**A backgrounder on using herdr — and the four decades of terminal multiplexers behind it — to hold several facets of one topic in view, for your own thinking first and for agents second**

**Mark Bruns · 2026-12-11 · grounded in herdr 0.9.5 as installed here**

**One honest limitation, stated first:** I cannot browse. Everything below is from memory of the literature and of the tools, with `[verify]` on every citation. **There is no public corpus of "using herdr for personal thinking" essays that I am aware of** — the tool is new and its published material is about running coding agents. The nearest real precedents are tmux/zellij/Emacs workflow writing and the HCI research on spatial arrangement and task switching, and that literature is better than the blog posts would have been.

---

## 1. Three different things get called "multiplexing"

The instinct is right and the vocabulary is confused. These are different activities with different economics, and only one of them is cheap.

| Mode | What it is | Example | Cost | Verdict |
|---|---|---|---|---|
| **Parallel facets** | several views of *one* problem, held simultaneously | six sources on one question, all visible | low, if read-only | **this is the win** |
| **Parallel tasks** | several *unfinished* problems in progress | three half-written papers | high — attention residue | use sparingly |
| **Parallel agents** | delegation of facets or tasks to subprocesses | four agents, one per source | medium, plus drift and cost | powerful, needs a reader |

**The distinction that matters, in one line:** *a pane that is read from is cognition; a pane that is being written to is a commitment.* Six panes of reading is a library. Six panes of writing is six unfinished things, and the literature on unfinished things is unkind (§2.2).

---

## 2. What the evidence actually says

### 2.1 Spatial arrangement is cognition, and this is the strongest support for the idea

| Finding | Source | What it means for a herdr layout |
|---|---|---|
| **External representations reduce cognitive load** by making structure inspectable rather than remembered | Zhang & Norman (1994), *Cognitive Science* **[verify]** | a facet does not need to be memorised if it is *placed* |
| **People use space intelligently**: arranging objects to simplify inference, to cue memory, and to offload tracking | Kirsh (1995), "The intelligent use of space" **[verify]**; Kirsh & Maglio (1994) on epistemic vs pragmatic action **[verify]** | pane position is a memory device, not decoration |
| **Spatial constancy aids retrieval** — items keep their place, and the place does the remembering | Czerwinski et al. (1999) on spatial location memory **[verify]**; Robertson et al., *Data Mountain* (1998) **[verify]** | **the same facet must live in the same pane for weeks** |
| **Cognition is distributed across people and artefacts** | Hutchins, *Cognition in the Wild* (1995) **[verify]** | the workspace *is* part of the thinking, so its shape is a design decision |

**The conclusion from this block:** the instinct to *see several facets at once* is well-founded, and it works because **place is cheaper than memory.** A layout that changes every day throws away the only advantage the medium has.

### 2.2 Switching costs are real, but they are not where people think

| Finding | Source | The practical rule |
|---|---|---|
| **Switch costs come from changing task set, not from having windows open** | Rubinstein, Meyer & Evans (2001) **[verify]** | keep the panes; avoid changing *what kind of work* you are doing |
| **Attention residue**: unfinished goals keep consuming resources after you leave them | Leroy (2009) **[verify]** | finish or explicitly park a facet; do not leave it half-decided |
| **Resumption lag** after an interruption is measurable, and external cues reduce it | Altmann & Trafton (2002) **[verify]** | leave a written "where I was" in the pane, not in your head |
| **Interrupted work is faster but more stressful and more effortful** | Mark, Gudith & Klocke (2008) **[verify]** | the stress is the cost, and it accumulates across a day |
| **Heavy media multitaskers are worse at filtering irrelevance** | Ophir, Nass & Wagner (2009) **[verify]** | a man who *likes* six panes should be suspicious of his own filter |

**The synthesis:** *panes are cheap; **unresolved** panes are expensive.* The design goal is not fewer panes — it is **more panes that are finished, read-only, or explicitly parked.**

### 2.3 Foraging: why several patches visible beats one patch in depth

| Concept | Source | Consequence |
|---|---|---|
| **Information foraging**: people follow "scent" and abandon patches when the rate of return falls | Pirolli & Card (1999) **[verify]** | switching is rational when scent dies; visible alternatives make that judgement possible |
| **The patch-leaving problem** | same | a survey view lets you *see* that the current source is spent |
| **Marginal value of a source** | same | six visible facets make the marginal comparison cheap |

**This is the honest argument for the multi-facet view:** it does not make you smarter; it makes **patch-leaving decisions cheap**. That is worth a lot, and it is a narrower claim than "multiplexing is better".

---

## 3. The genealogy, and what each ancestor teaches

| Tool | Year | Its lesson for this problem |
|---|---|---|
| **screen** | 1987 | persistence: the session outlives the connection; work survives a dropped link |
| **tmux** | 2007 | **the prefix key and named sessions**: structure with almost no chrome; sessions as contexts |
| **byobu / tmuxinator / teamocil** | 2009– | **layouts as code**: a facet arrangement should be a file, not a habit |
| **zellij** | 2021 | discoverability: a visible keyhint bar lowers the cost of the first week |
| **wezterm / kitty** | 2018– | mux *in* the terminal: splits without a server |
| **Emacs** (registers, `winner-mode`, `eyebrowse`, `persp-mode`) | 1985– | **named window configurations** = saved facet layouts, decades before it was fashionable |
| **Hyprland** (workspaces, `special` scratchpad, master/dwindle) | 2022– | spatial workspaces on a tiling compositor; the scratchpad is the "parked facet" |
| **Stage Manager / Mission Control** | 2022 / 2007 | the mainstream attempt at the same thing, weaker because the layout is not stable |
| **Dynamicland** | 2017– | the radical claim: **the room is the computer**; arrangement is the program **[verify]** |

**Herdr's place in the genealogy:** it is tmux's structure (workspace → tab → pane, prefix key, persistent server) with **agents as first-class objects** — `agent list`, `agent wait`, `send-text`, lifecycle reporting — and a **socket API** that makes layouts scriptable. That combination is the new part, and it is exactly what the facet workflow needs: layouts that can be declared, and agents that can be watched without being visited.

---

## 4. The four modes of a facet, and the pane budget for each

This is the core of the answer to "what should I be thinking about". A facet is not one activity; it is four, and each has a different layout.

| Mode | The question | Layout | Pane budget | Time box |
|---|---|---|---|---|
| **Survey** | what are the facets, and which are alive? | 4–6 read-only panes, one source each, no writing | 4–6 | 25 min |
| **Converge** | which two facets actually carry the argument? | 2 panes side by side, one scratch file | 2 + 1 | 25 min |
| **Deep** | what does this one source actually say? | **one pane, zoomed** | 1 | 25 min |
| **Write** | what is the claim, in one page? | one pane, the file; nothing else | 1 (+1 ambient) | 25 min |

**The rule that makes the whole thing work:** *the number of panes is a function of the mode, not of the topic.* A man who keeps six panes open while writing is not multi-faceted; he is interrupted by his own layout.

### 4.1 The mode switch is the ritual

In herdr, that is one key: **`prefix+z` (zoom)**. Zoom is the deep mode. Un-zoom is the survey. **A layout that supports one keystroke between "see everything" and "see one thing" is worth more than any plugin**, because the switch is the thing a man will not do if it costs three actions.

---

## 5. Herdr specifics, as they exist on this machine (0.9.5)

| Need | Command / key | Note |
|---|---|---|
| A facet | `herdr workspace create` + `rename` | **one workspace per facet**; the workspace is the container that persists |
| A phase of a facet | `tab create` | survey / converge / deep, or source-by-source |
| A source | `pane split` (`prefix+h`, `prefix+v`) | one pane per source, **named** (`pane rename`) |
| Deep focus | `prefix+z` zoom | the mode switch |
| Read-only discipline | no command — a rule | one pane per facet never receives input |
| Watch agents without visiting | `herdr agent list`, `agent wait` | status as a *signal*, not a window |
| Scripted layout | `herdr api`, `workspace/pane subcommands` | layouts as code, the tmuxinator lesson |
| Ambient signal | a small pane running a slow loop | the wallpaper-that-reports |

### 5.1 Three layouts worth building first

**A. The survey (four panes, no writer).** Left column: two sources. Right column: two sources. Bottom: one 3-line scratch, for the single sentence that survived. **Nothing in this layout is ever typed into except the scratch.**

**B. The convergence (two panes plus one).** The two facets that survived, side by side, and a scratch file beneath. This is where a paper actually gets decided.

**C. The deep pane (one, zoomed).** No tab bar visible if the theme allows it, no notifications, one file. **Enter with `prefix+z`, leave with `prefix+z`**, and log the minutes.

---

## 6. The agent dimension: three patterns and one failure

| Pattern | What it looks like | When it beats doing it yourself | The cost |
|---|---|---|---|
| **Facet agents** | one agent per source, each summarising to a file | more than three sources, and you want all three read | cost per solved task ×3 |
| **The critic pane** | one agent whose only job is to attack the draft | always, for anything you intend to publish | one more read |
| **The synthesizer** | one agent reads the five summaries and proposes the claim | after survey, before converge | it will flatten disagreements |
| **Agent theatre** | four agents running, nobody reading their output | never | the illusion of progress, plus tokens |

**Two rules from the papers already written in this repo, applied here:**

1. **Agents write to files, not to panes.** A pane is a window; a file is the archive. Panes are lost when the session ends, and the session *will* end.
2. **n − 1 panes watch 1 pane.** If six agents run, one of them must be the reader whose output is a single page — otherwise the multiplexing has moved the bottleneck from writing to triaging.

**And the economics, from `plans/cost-per-solved-task.py`:** the measured spread on the same corpus was **32×** between models ($0.0166 to $0.53 per passed task). Multiplexing multiplies *whatever your per-task cost is*, so **the cheapest model that passes the gate is the one to run in parallel**; the expensive one belongs in the single deep pane.

---

## 7. Ten rules, each with the failure it prevents

| # | Rule | Failure prevented |
|---|---|---|
| 1 | **One workspace per facet, named, kept for weeks** | the layout churn that destroys spatial memory |
| 2 | **Panes are read-only except one** | the six-unfinished-drafts disease |
| 3 | **Pane count = f(mode), not f(topic)** | interruption by your own workspace |
| 4 | **`prefix+z` is the only mode switch** | the three-action friction that stops the ritual |
| 5 | **Every facet ends with one written sentence** | attention residue, and the illusion of having "looked at it" |
| 6 | **Park, don't abandon**: a facet you stop today gets a one-line "where I was" | resumption lag when you return |
| 7 | **Kill day, once a week** (Friday, with the prune) | workspace accumulation, the pane equivalent of a hoard |
| 8 | **Agents summarise to files, and one agent reads** | triage becoming the new bottleneck |
| 9 | **The ambient pane must be boring** (a slow signal, never a notification) | ambient awareness turning into ambient anxiety |
| 10 | **Measure the mode, not the panes**: minutes in survey vs deep, per week | confusing activity with thinking |

### 7.1 The one failure this whole approach invites

**The survey that never converges.** Six panes of sources, alive and interesting, and no paper. The literature's name for it is *exploration without exploitation*; the practical name is **a browser with extra steps**. The defence is structural: **the convergence layout is mandatory, and it has a date.** A facet that has not converged by its date becomes one line in the ledger and is killed.

---

## 8. A first experiment, this week, with a date

| Element | Design |
|---|---|
| **The facet** | whichever question is currently the largest in your head — not a training paper, a real one |
| **The layout** | survey: four panes, four sources, one scratch. Same four panes for five days. |
| **The ritual** | 25 minutes survey, then `prefix+z` for 25 minutes deep, twice a day |
| **The measure** | (a) minutes in each mode, (b) one line per session: *what did the multi-facet view let me see that one pane would not have*, (c) whether the facet converged by Friday |
| **The cost** | one workspace, four panes, zero agents on day one |
| **The verdict** | Friday: did the survey produce a claim, or a reading list? |
| **Second run** | add one critic agent, and see whether the claim improves or only gets longer |

**The measurement that decides whether this is a practice or a hobby:** *number of facets that converged to a written sentence, per week.* Not panes opened. Not sources read. **Converged sentences.**

---

## 9. Reading list

### 9.1 The research that grounds the instinct

- **Zhang, J., & Norman, D. A. (1994).** Representations in distributed cognitive tasks. *Cognitive Science.* **[verify]**
- **Kirsh, D. (1995).** The intelligent use of space. *Cognitive Science.* **[verify]** — the single best paper for this question.
- **Kirsh, D., & Maglio, P. (1994).** On distinguishing epistemic from pragmatic action. **[verify]**
- **Hutchins, E. (1995).** *Cognition in the Wild.* **[verify]**
- **Pirolli, P., & Card, S. (1999).** Information foraging. *Psychological Review.* **[verify]**
- **Czerwinski, M., et al. (1999).** Spatial location memory and document retrieval. **[verify]**
- **Robertson, G., et al. (1998).** *Data Mountain*: spatial memory for document management. **[verify]**
- **Rubinstein, J., Meyer, D., & Evans, J. (2001).** Executive control of cognitive processes in task switching. **[verify]**
- **Leroy, S. (2009).** Attention residue. **[verify]**
- **Altmann, E., & Trafton, J. (2002).** Memory for goals; resumption lag. **[verify]**
- **Mark, G., Gudith, D., & Klocke, U. (2008).** The cost of interrupted work. **[verify]**
- **Ophir, E., Nass, C., & Wagner, A. (2009).** Cognitive control in media multitaskers. **[verify]**

### 9.2 The practice writing worth reading

- **Jef Raskin, *The Humane Interface* (2000)** — modes are dangerous; the zoom-and-replace idea. **[verify]**
- **Bret Victor, "Explorable Explanations" and "A Ladder of Abstraction"** — multiple views of one thing as a design principle. **[verify]**
- **Andy Matuschak, "Evergreen notes" and the notes on *sliding panes*** — the same idea in a knowledge base. **[verify]**
- **Michael Nielsen, "Augmenting Long-term Memory"** — tools that change what you can think, not just what you can store. **[verify]**
- **Ink & Switch essays** — local-first software, and tools as materials. **[verify]**
- **Tom Ryder, "Unix as IDE"** and the tmux/screen tradition of *composition instead of applications*. **[verify]**
- **Julia Evans' tmux zine** — the clearest short treatment of panes as a working habit. **[verify]**
- **Brian Hogan, *tmux: Productive Mouse-Free Development* (2012)** — layouts as code. **[verify]**
- **Gwern, "Design of this site" and the tools notes** — one man's long-running experiment in a personal toolchain. **[verify]**

### 9.3 On agents in a multiplexed workspace

- **Herdr's own docs:** `https://herdr.dev/agent-guide.md` and `https://herdr.dev/llms.txt` (the CLI itself points at these). **[verify]**
- **`herdr --skill`** — the built-in skill, which is the authoritative description of pane/agent control. **[verify]**
- The repo's own instruments: `plans/cost-per-solved-task.py`, `plans/compare/`, `plans/metacognition-card.md`.

---

## 10. What to be thinking about, in five questions

1. **Which mode am I in?** Survey, converge, deep, write. The layout should answer this before the question is asked.
2. **Is this pane read from or written to?** If written to, it is a commitment, and commitments are capped.
3. **What did the multi-facet view let me see that one pane would not have?** If the answer is nothing, the layout is decorative.
4. **Has this facet converged, or is it a reading list with a title?** Convergence has a date.
5. **What is the agent's output, in one page, and who reads it?** If nobody, the agent is theatre.
