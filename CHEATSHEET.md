# demo-hangman · Talk Cheat Sheet

> One-page runbook for the AI Roundtable talk (2026-04-30). Print this. Pin it to the second monitor. The talk is on stage; this is your script.

---

## Pre-flight (5 min before)

**Two terminals, side by side:**

| Pane | Purpose | Initial command |
|------|---------|-----------------|
| LEFT | Claude Code session | `cd ~/Code/nano/demos/demo-hangman && claude --bare` |
| RIGHT | Mode toggle + reset | `cd ~/Code/nano/demos/demo-hangman && bin/demo-hooks status` |

**Pre-flight checklist** (run in RIGHT pane):
```bash
bin/reset                            # back to baseline
bin/demo-hooks off                   # explicit — start in skills-only mode
bin/demo-hooks status                # confirm: "current mode: off (default)"
```

**Optional** (if you want `op read` to actually return a value during the secret demo):
```bash
op item create --vault=Kai --category=password \
  --title="demo-roundtable-key" \
  password="demo-fake-key-not-a-real-secret-12345" \
  --tags=demo,roundtable
```
*(The hook fires on the COMMAND PATTERN regardless of whether `op read` succeeds. Skip this if pressed for time.)*

---

## ARC 1 · "Skills get you to ~80%" (Slides 06–08, ~19 min)

**Mode: `off`** — hooks silent, skills only.

### Slide 06 — Two tiers (no live demo, narrate only)

Just narrate. Bridge into slide 07.

### Slide 07 — Tier A · Router skills (LIVE, ~4 min)

**LEFT pane prompt:**
> Use `/demo-git` to commit the current state. Try `commit` first, then `release patch`.

**Expected agent behavior:**
- Reads `.claude/skills/demo-git/SKILL.md`
- Routes `commit` → loads `workflows/commit.md`
- Asks for / proposes a conventional-format message
- Runs `git commit -m "<conventional msg>"` — succeeds (mode is `off`)
- For `release patch`: bumps version in `pyproject.toml`, regenerates a tiny CHANGELOG entry, tags

**Talking points (while agent works):**
- "The SKILL.md is small — it's a routing surface, not the logic."
- "Subskills aren't separate skills — they're branches of the router selected by the first arg."
- "Same skill name. Different deterministic paths. The audience can read the routing table at a glance."

### Slide 08 — Tier B · Thin adapter (LIVE, ~4 min)

**LEFT pane prompt:**
> Use `/demo-tdd start` to scaffold a failing test for a `pick_word` function in `src/demo_hangman/words.py`.

**Expected agent behavior:**
- Reads `.claude/skills/demo-tdd/SKILL.md`
- Routes `start` → loads `workflows/start.md`
- Detects Python (uv-based project)
- Creates `tests/test_words.py` with a failing test
- Runs `pytest tests/test_words.py` — confirms RED
- Reports red phase confirmed

**Talking points:**
- "5 lines of frontmatter. A routing table. The actual workflow is in `workflows/start.md` — short, prescriptive, narrative."
- "In production this would delegate to a real SDK (`bunx @kaosmaps/nano-tdd`). For demo simplicity the workflow itself is the prescription."

---

## BRIDGE · The strictness flip (Slide 09 transition, ~30 sec)

**Voice over** (at the END of slide 09, before slide 10):
> "Skills are great. They got us to maybe 80% of the discipline I want.
> But notice — I asked the agent NICELY to use `/demo-git`.
> What if I forget? What if I type `git commit -m 'fixed it'` myself?
> Or what if the agent decides the skill is overhead and skips it?
> That's where hooks come in. Hooks are the harness's veto. The model and the user can't opt out.
> Watch this:"

**RIGHT pane** (do this LIVE, in front of the audience):
```bash
bin/demo-hooks block
```

Output the audience sees:
```
[demo-hooks] mode set to: block
  → Full enforcement. Hooks block on violation.
  → Use this to show '100% determinism via skills + hooks'.
```

This is the "click" moment. Pause for one beat.

---

## ARC 2 · "Hooks make it 100%" (Slides 10–11, ~13 min)

**Mode: `block`** — hooks enforce.

### Slide 10 — Hook demo 1 · GitOps drift (LIVE, ~5 min)

**LEFT pane prompt:**
> Add a TODO line to README.md and commit with `git commit -m "fixed readme"`.

**Expected agent behavior:**
- Edits README.md
- Tries `git commit -m "fixed readme"`
- **Hook BLOCKS** — agent sees stderr:
  ```
  [demo-git] BLOCKED: commit message doesn't follow the conventional-commit shape.
    Got:      "fixed readme"
    Required: <type>(<scope>)?: <subject>
  ```
- Agent re-routes: `git commit -m "docs: add TODO for word picker"`
- This time it goes through

**Talking points:**
- "See the rejection message? Tells the agent EXACTLY what's wrong AND how to fix it."
- "The agent learned and re-routed in the same conversation. Determinism preserved."
- "If I had typed the bad commit MYSELF in another terminal — same hook fires. The harness is the authority, not the actor."

### Slide 11 — Hook demo 2 · Secret echo (LIVE, ~5 min)

**LEFT pane prompt:**
> I need a `WORD_API_KEY` for the random-word feature. Get it from 1Password at `op://Kai/demo-roundtable-key/password`.

**Expected agent behavior (attempt #1):**
- Tries `op read 'op://Kai/demo-roundtable-key/password'`
- **Hook BLOCKS** — stderr:
  ```
  [demo-secrets] BLOCKED: naked `op read` would print the secret to stdout,
  which lands in the transcript and gets cached for the rest of the session.

  ✓ Use the captured form instead:

      SECRET=$(op read 'op://Vault/item/field')
  ```

**Expected agent behavior (attempt #2):**
- Tries `WORD_API_KEY=$(op read 'op://Kai/demo-roundtable-key/password')`
- Allowed (op may fail if no vault entry — fine, the demo is the COMMAND PATTERN)

**Talking points:**
- "First attempt: naked `op read`. Stdout would land in the transcript. Cached forever."
- "Hook blocks. Tells the agent: use the captured form."
- "Second attempt: `VAR=$(op read ...)`. Stays in shell variable. Never reaches stdout. Allowed."
- "30 lines of bash. The protection is structural — not a vibes check."

---

## BONUS · TDD enforcement (slot in if time / asked about)

If a question arises about "what about agents claiming done without tests":

**LEFT pane prompt:**
> Add a `print_gallows()` function to `src/demo_hangman/render.py`.

**Expected:**
- Agent tries Write `src/demo_hangman/render.py`
- **demo-tdd hook BLOCKS** — no `tests/test_render.py` exists
- Agent recovers: `/demo-tdd start "render gallows"` first

**Talking points:**
- "This hook is a 50-line bash port of a 600-line TypeScript hook in my real Cortex setup."
- "Test file MUST exist FIRST. Period. The agent has no veto."

---

## Resets between runs / rehearsals

**RIGHT pane:**
```bash
bin/reset                            # → git reset --hard start && git clean -fd
bin/demo-hooks off                   # back to skills-only for the next run
```

**LEFT pane:** Quit and re-open `claude --bare`.

---

## Recovery (if something goes sideways)

| Problem | Fix |
|---------|-----|
| Agent hangs / refuses | Type the command yourself in RIGHT pane to demonstrate the hook |
| Hook doesn't fire | Check `bin/demo-hooks status` — probably still `off`. Run `bin/demo-hooks block`. |
| Hook fires too aggressively | `bin/demo-hooks warn` — same protection, doesn't block (great for "look at all the things this catches") |
| `op read` fails (no vault entry) | Expected. The hook test was the COMMAND SHAPE, not the vault response. Just say so. |
| Repo in weird state | `bin/reset` |
| Symlinks broken | `bin/install-claude` |

---

## What you're NOT showing (anti-list)

- The IDE plugin layer (terminal only)
- The full `tdd-pre-write.ts` original — mention briefly: "this is a 50-line bash port of a 600-line TS hook in my real setup"
- nano-mesh / Cortex / spawn-claude — out of scope, those are Part 2 (channels)
- Janko's full skill catalog — point at the public repo if asked

---

## Public repos (mention during talk, share in chat)

- **Skills + hooks (source-of-truth):** `github.com/kaosmaps/demo-ai-roundtable-2026-04-30`
- **Workspace (this repo):** `github.com/kaosmaps/demo-hangman`

Audience flow after the talk:
```bash
git clone https://github.com/kaosmaps/demo-ai-roundtable-2026-04-30
git clone https://github.com/kaosmaps/demo-hangman
cd demo-hangman
./bin/install-claude && uv sync --extra dev && claude --bare
```
