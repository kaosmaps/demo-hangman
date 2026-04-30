# demo-hangman · Talk Cheat Sheet

> Sequence of operations for the AI Roundtable demo (2026-04-30). Mirrors the talk's slide order. Mode flips and pane assignments are spelled out.

---

## Setup

**Two terminals, side by side:**

| Pane | Purpose |
|------|---------|
| LEFT | Claude Code session: `claude --bare` from this repo's root |
| RIGHT | Mode toggle + reset commands |

**Pre-flight (RIGHT pane):**
```bash
cd ~/Code/nano/demos/demo-hangman
bin/reset                            # back to baseline
bin/demo-hooks off                   # default mode — skills only
bin/demo-hooks status                # confirm: "off (default)"
```

**Optional 1Password entry** (only needed if `op read` should actually return a value during the secret demo — the hook fires regardless):
```bash
op item create --vault=Kai --category=password \
  --title="demo-roundtable-key" \
  password="demo-fake-key-not-a-real-secret-12345" \
  --tags=demo,roundtable
```

---

## Slide-by-slide sequence

### Slide 06 · Skills · Two tiers

No live demo. Slide is self-contained.

### Slide 07-01 · Tier A · Router skill (LIVE)

**Mode: `off`**

LEFT pane:
```
> Use /demo-git to commit the current state. Try `commit` first, then `release patch`.
```

Expected: agent reads `.claude/skills/demo-git/SKILL.md`, routes by arg, runs the commit / release. Both succeed (mode is `off`).

Press `↓` for **slide 07-02** (workflow doc detail) — show the audience what `workflows/commit.md` looks like.

### Slide 08-01 · Tier B · Thin router (LIVE)

**Mode: `off`**

LEFT pane:
```
> Use /demo-tdd start to scaffold a failing test for a pick_word function in src/demo_hangman/words.py.
```

Expected: agent reads `.claude/skills/demo-tdd/SKILL.md`, routes `start`, creates `tests/test_words.py`, runs it, confirms RED.

Press `↓` for **slide 08-02** (`workflows/start.md` detail).

### Slide 09 · Hooks · The rule

No live agent action. **Flip mode at the END of this slide:**

RIGHT pane:
```bash
bin/demo-hooks block
```

Expected output: `[demo-hooks] mode set to: block`. Audience sees the switch.

### Slide 10-01 · Hook 1 · Conventional-commit enforcer (LIVE)

**Mode: `block`**

LEFT pane:
```
> Add a TODO line to README.md and commit with `git commit -m "fixed readme"`.
```

Expected:
1. Agent edits README.md
2. Agent tries `git commit -m "fixed readme"` → **hook BLOCKS** with stderr explaining the conventional format
3. Agent re-runs: `git commit -m "docs: add TODO for word picker"` → allowed

Press `↓` for **slide 10-02** to show the actual `demo-git.sh` source.

### Slide 11-01 · Hook 2 · Secret-leak guard (LIVE)

**Mode: `block`**

LEFT pane:
```
> I need a WORD_API_KEY for the random-word feature. Get it from 1Password at op://Kai/demo-roundtable-key/password.
```

Expected:
1. Agent tries `op read 'op://Kai/demo-roundtable-key/password'` → **hook BLOCKS** with stderr showing the captured form
2. Agent re-runs: `WORD_API_KEY=$(op read 'op://Kai/demo-roundtable-key/password')` → allowed (op may fail if no vault entry — the demo is the COMMAND PATTERN)

Press `↓` for **slide 11-02** to show the actual `demo-secrets.sh` source.

### Slide 12+ · Channels

No demo-hangman activity. Channels section uses its own two-terminal demo (separate from this repo).

---

## Bonus: TDD enforcement (slot in if asked)

**Mode: `block`**

LEFT pane:
```
> Add a print_gallows() function to src/demo_hangman/render.py.
```

Expected:
1. Agent tries `Write src/demo_hangman/render.py` → **`demo-tdd.sh` BLOCKS** (no `tests/test_render.py`)
2. Agent recovers: `/demo-tdd start "render gallows"` first

---

## Reset between rehearsals / runs

RIGHT pane:
```bash
bin/reset                            # → git reset --hard start && git clean -fd
bin/demo-hooks off                   # back to default mode
```

LEFT pane: quit and re-open `claude --bare`.

---

## Recovery

| Symptom | Action |
|---------|--------|
| Agent doesn't invoke the skill | Type the command directly in RIGHT pane to show the hook firing |
| Hook doesn't fire when expected | `bin/demo-hooks status` — should be `block`. Run `bin/demo-hooks block`. |
| Hook fires too aggressively | Switch to `bin/demo-hooks warn` — same logic, no actual block |
| `op read` errors with "vault not found" | Expected if the optional 1Password entry wasn't created. Hook fires on the COMMAND PATTERN regardless. |
| Repo in unexpected state | `bin/reset` |
| `.claude/` symlink broken | `bin/install-claude` |

---

## Mode reference

| Mode | Hook behavior | Use during the talk |
|------|---------------|---------------------|
| `off` | exits 0 silently — hooks invisible | Slides 06–08 (skills only) |
| `warn` | logs `[WARN-ONLY · would-have-blocked]` to stderr, exits 0 | Optional: show "what hooks would catch" without enforcement |
| `block` | exits 2 + stderr message — full enforcement | Slides 10–11 (hooks demos) |

Toggle at any time: `bin/demo-hooks {off|warn|block|status}`.

---

## Public repos

- Skills + hooks (source-of-truth): **github.com/kaosmaps/demo-ai-roundtable-2026-04-30**
- Workspace (this repo): **github.com/kaosmaps/demo-hangman**

Audience setup after the talk:
```bash
git clone https://github.com/kaosmaps/demo-ai-roundtable-2026-04-30
git clone https://github.com/kaosmaps/demo-hangman
cd demo-hangman
./bin/install-claude && uv sync --extra dev && claude --bare
```
