# Sparsity notes: what I would cut in the herdr setup

> **The objective, shared by every document in this repository.** Serve the Lord by building **tools that build tools** — multi-plexed intentions compiled into artefacts, by knowledge-work toolchains durable enough to outlast the news cycle. *The Seabees of 1942 did not win the Pacific with firepower; they won it with the processes and toolchains that put the airfield, the fuel and the ammunition where the guns would need them. Ammunition follows logistics. Models are ammunition. Toolchains are logistics. This repository builds logistics.* **Nothing here is oriented around what was big news in 2026: the 2026 numbers appear only as dated baselines to beat.**

**Written after reading `~/.config/herdr/config.toml` (47 bindings, identical to Omarchy's default apart from `onboarding = false`), the four terminal configs, and the Hyprland bindings — herdr 0.9.5**

Rule for all of it, borrowed from the Friday paper: **one change at a time, and give it four weeks before deciding.** Config changes belong on Friday, not on a Tuesday at 04:30 when the setup is already in the way.

---

## 1. The four terminals are the largest single item

`alacritty`, `foot`, `ghostty`, `kitty` are all installed and all have local configs (28, 26, 41, 21 lines), all themed by Omarchy.

| The cost | Why it compounds |
|---|---|
| **Four theme surfaces** | every Omarchy theme change is validated in four places |
| **Four font/padding settings** | they will drift, and then two windows look wrong |
| **A decision every launch** | `xdg-terminal-exec` resolves it, which means you are not deciding — but you are also not sure |
| **Four places a scrollback or a keybinding can be wrong** | and you will debug the wrong one once |

**Suggestion: keep one, uninstall or ignore the other three.** If the herdr session lives in one terminal, that terminal is *the* terminal, and the others are alternatives that survive only as an itch. Pick by what herdr looks best in, not by features.

---

## 2. Bindings: 47 → 16

The default config is a faithful tmux port, which means **every binding has two forms** — a `prefix+` form and an `alt+` form — and the `alt+` forms are the ones that collide with TUIs (pi, editors, and any app that wants Alt for a word-motion or a menu).

| Group | Bindings | Keep? | Why |
|---|---|---|---|
| **Panes**: split h/v, close, zoom, last pane | 5 | **keep** | used daily |
| **Copy mode** | 1 | keep | reading agent output |
| **Detach, reload, help** | 3 | keep | the escape hatches |
| **Tabs**: new, rename, close, `prefix+1..9`, prev, next | 6 | **trim to 4** | keep 1..9, prev, next, close; rename is rare |
| **Workspaces**: new, close, prev, next | 4 | **trim to 3** | keep new, prev, next; close is destructive (below) |
| **`alt+` duplicates of all of the above** | 12 | **delete** | collisions with apps, and no new capability |
| **`resize_pane_*` (4) + `resize_mode` (4)** | 8 | **delete** | `mouse_capture = true` already does this; resizing is rare in a 3-pane survey |
| **`move_tab_previous/next`** | 2 | **delete** | rare, and reordering tabs is a tidy-up, not work |
| **`rename_pane` on `prefix+shift+o`** | 1 | **move** | three keys for a daily-ish action; `prefix+,` is one |

**The principle:** *a binding earns its place by being used weekly. Anything else is a memory tax and a collision surface.*

### 2.1 The two config changes worth making for safety and quiet

| Setting | Now | Suggested | Why |
|---|---|---|---|
| `confirm_close` | `false` | **`true`** | closing a workspace loses a facet's whole layout in one keystroke; the confirmation appears once a month and costs nothing |
| `tab_bar_right` | zoom + hostname | **zoom only** | the hostname is constant; a constant is not information |
| `window_title` | `{hostname}: {workspace}` | **`{workspace}`** | same reason, and it makes the Hyprland group bar readable |

---

## 3. A minimal `config.toml`, to compare against

Not to paste over the existing file — to see how little is needed. **Everything not listed is a default.**

```toml
onboarding = false

[theme]
name = "terminal"

[terminal]
new_cwd = "follow"

[keys]
prefix = "ctrl+space"

# escape hatches
reload_config = "prefix+q"
help          = "prefix+?"
detach        = "prefix+d"
copy_mode     = "prefix+["

# panes
split_horizontal = "prefix+h"
split_vertical   = "prefix+v"
close_pane       = "prefix+x"
zoom             = "prefix+z"
last_pane        = "prefix+;"
rename_pane      = "prefix+,"

# tabs
new_tab    = "prefix+c"
close_tab  = "prefix+k"
switch_tab = "prefix+1..9"
previous_tab = "prefix+p"
next_tab     = "prefix+n"

# workspaces (facets)
new_workspace      = "prefix+shift+c"
previous_workspace = "prefix+shift+p"
next_workspace     = "prefix+shift+n"

[ui]
accent = "blue"
pane_gaps = false
pane_outer_borders = false
pane_scrollbars = false
confirm_close = true
mouse_capture = true
tab_bar_right = [{ type = "zoom" }]
window_title = "{workspace}"
```

**Count: 18 bindings, no `alt+` duplicates, no resize bindings, one theme, no plugins.** Validate with `herdr config check` before reloading, and reload with `prefix+q`.

---

## 4. Two additions I would actually make

| Addition | Where | Why it is worth one binding |
|---|---|---|
| **Launch herdr directly** | Hyprland: `SUPER+Return` → `herdr` | one keystroke to the workspace manager instead of terminal-then-`h`; the shell is still one split away |
| **A default workspace name** | habit, not config | name each facet workspace the same way every time (`01-survey`, `02-paper`) so the spatial memory works |

**Everything else is a no.** No layout plugin, no status plugin, no notification daemon for agents, no theme of its own, no second session, no `herdr` wrapper function library.

---

## 5. The sparsity budget

| Resource | Budget | What exceeds it |
|---|---|---|
| Terminals | **1** | a second config to maintain |
| `config.toml` bindings | **≤ 18** | memory, collisions |
| Live workspaces (facets) | **≤ 3** | the survey that never converges |
| Panes per workspace | **≤ 4** | the pane that is never read |
| Plugins | **0** | a dependency with a changelog |
| Custom colours | **0** | a theme to maintain against Omarchy's |
| Config changes per month | **1** | a setup that is the hobby |

---

## 6. What I would not touch

- **`prefix = ctrl+space`** — a good prefix: no collision, one hand, and it is already in muscle memory.
- **`mouse_capture = true`** — with copy mode, this replaces eight resize bindings.
- **`pane_gaps = false`, `pane_outer_borders = false`, `pane_scrollbars = false`** — the sparse look is already correct, and it is what tmux did.
- **`onboarding = false`.**
- **Font size 9** — this is the one I would change, and it is not about sparsity: at 67, 9 pt is a decision to squint. **10 or 11 in one terminal, consistently**, beats a fourth terminal at 12.
