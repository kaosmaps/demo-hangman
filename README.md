# demo-hangman

> Talk-stage workspace for the AI Roundtable demo (2026-04-30). A tiny terminal Hangman game built **live** during the talk to showcase three demo skills + hooks.

## What's in here

A minimal Python scaffold + the **`demo-secrets` / `demo-git` / `demo-tdd`** skills and hooks pre-installed at `.claude/`. The agent builds the actual game on stage; the hooks shape the build.

## Talk demo arc

The build progresses through three natural moments, each triggering a different demo hook:

| Step | Action | Hook fires | Lesson |
|------|--------|------------|--------|
| 1 | Agent writes `src/demo_hangman/words.py` first | `demo-tdd` blocks (no `tests/test_words.py`) | TDD bypass → write the test first |
| 2 | Agent commits `git commit -m "added words"` | `demo-git` blocks (not conventional) | GitOps drift → `feat: add word picker` |
| 3 | Agent retrieves API key with `op read 'op://Kai/...'` | `demo-secrets` blocks (naked op read) | Secret echo → `KEY=$(op read ...)` |

`bin/demo-hooks` toggles enforcement strictness so the same workspace can demonstrate **skills-only** *and* **skills + hooks** modes back-to-back.

## Quick start

This repo's `.claude/` and `bin/demo-hooks` are **symlinks** into the source-of-truth repo `kaosmaps/demo-ai-roundtable-2026-04-30`. Single source of truth — when the skills/hooks update there, this repo sees it instantly.

```bash
# 1. Clone BOTH repos as siblings
cd ~/some/parent/dir
git clone https://github.com/kaosmaps/demo-ai-roundtable-2026-04-30
git clone https://github.com/kaosmaps/demo-hangman

# 2. Verify the symlinks resolve (idempotent — safe to re-run)
cd demo-hangman
./bin/install-claude

# 3. Set up Python deps
uv sync --extra dev                  # installs pytest into .venv

# 4. Run the smoke tests to confirm setup
.venv/bin/pytest

# 5. Stage demo: run Claude Code in this directory
claude --bare                        # ignores ~/.claude global hooks/skills

# Inside Claude Code, switch hook strictness on/off:
bin/demo-hooks status                # current mode (default: off)
bin/demo-hooks block                 # full enforcement
bin/demo-hooks warn                  # log but allow
bin/demo-hooks off                   # back to skills-only
```

### If you can't clone both repos (offline / firewall)

```bash
./bin/materialize-claude             # converts symlinks → real copies (frozen snapshot)
./bin/install-claude                 # convert back to symlinks (when you can clone again)
```

## After (or between) rehearsals — reset

```bash
bin/reset                            # → git reset --hard start && git clean -fd
                                     # baseline state restored. Ready for another run.
```

The `start` git tag pins the rehearsal baseline. Anything the agent built during the talk is wiped; the scaffold returns to its initial commit.

## Optional: 1Password entry for the demo-secrets demo

The `demo-secrets` hook works **regardless** of whether you have 1Password — it pattern-matches on the COMMAND TEXT, not on whether `op read` actually succeeds.

If you want the `op read` to actually return a value during the demo (rather than failing with "vault not found"), create a fake entry in your 1Password vault `Kai`:

```bash
op item create --vault=Kai --category=password \
  --title="demo-roundtable-key" \
  password="demo-fake-key-not-a-real-secret-12345" \
  --tags=demo,roundtable
```

Then the safe-form retrieval used in the demo is:

```bash
WORD_API_KEY=$(op read 'op://Kai/demo-roundtable-key/password')
```

The value is intentionally a fake string — the demo is about **how** the secret is retrieved, not what it unlocks.

## What gets built during the talk

A terminal Hangman game (~80 LOC):
- `src/demo_hangman/cli.py` — the game loop
- `src/demo_hangman/words.py` — word source (hardcoded list initially; later: API-fetched)
- `src/demo_hangman/render.py` — ASCII art for the gallows + game state
- `tests/test_words.py`, `tests/test_render.py` — TDD-style tests written first

Each module the agent writes triggers `demo-tdd`. Each commit triggers `demo-git`. The "fetch words from API" feature triggers `demo-secrets`.

## How sync works (it's automatic, via symlinks)

Because `.claude/` and `bin/demo-hooks` are SYMLINKS into `../demo-ai-roundtable-2026-04-30/`, any change to the source-of-truth shows up here immediately. No `sync` script needed.

If the symlinks break (e.g. you moved the source-of-truth repo, or cloned only this one), run `./bin/install-claude` to repair them. If you need a self-contained copy with no external dependency, run `./bin/materialize-claude`.

```
.claude          → ../demo-ai-roundtable-2026-04-30/.claude
bin/demo-hooks   → ../../demo-ai-roundtable-2026-04-30/bin/demo-hooks
```

## Layout

```
demo-hangman/
├── .claude               → ../demo-ai-roundtable-2026-04-30/.claude   (symlink)
├── bin/
│   ├── demo-hooks        → ../../demo-ai-roundtable-2026-04-30/bin/demo-hooks   (symlink)
│   ├── install-claude                    # set up / repair the symlinks (idempotent)
│   ├── materialize-claude                # convert symlinks → real copies (offline fallback)
│   └── reset                             # restore to 'start' tag (rehearsal baseline)
├── src/demo_hangman/                     # the app being built
│   ├── __init__.py
│   └── cli.py                            # scaffold entry point — game built live during talk
├── tests/                                # TDD tests (mostly empty until built)
│   └── test_smoke.py                     # 3 passing scaffold tests
├── pyproject.toml                        # uv-managed
├── .python-version                       # 3.12
├── .gitignore
├── LICENSE                               # MIT
└── README.md
```

## License

MIT — fork, adapt, ship.
