# Changelog

## 0.3.2 — 2026-12-26
- Fixed: a new, resumed or forked session started without the project state. The `SessionStart` hook ran only after a
  compaction or `/clear`. It now runs at every session start, and stays silent in projects that do not use the method.
- Fixed: a long state could be lost at the resume. Over 10,000 characters, Claude Code keeps only a 2,000-character
  preview; with project memory, a state over the budget was dropped without a word. It is now cut and says so.
- Fixed: answers given just before leaving a session are recorded when the next one opens.
- Fixed: on a loaded Windows start, the hooks could pass their 10-second limit and be cut without a word: no state, and
  no question from the guard. The limit is now 60 seconds, and Windows needs one Python probe instead of two.
- Lessons of a project run on its own for a week: rules for long runs in `session`, one real use before closing a step
  in `close-step`, a life-cycle review in `milestone`.
- `setup`: checks for a git repository; run again, it updates or repairs the method instead of starting over.
- `session`: compares the state with git, and says what to write before leaving. README: how to update.

## 0.3.1 — 2026-12-20
- Guard (`hooks/guard.py`): closes 16 ways to run a guarded command without the owner's "yes", found by a bypass
  test bench. The same rules now apply inside `sh/bash/zsh -c`, `pwsh -Command`, `cmd /c` and `eval`; command
  substitutions (`$(echo git) push`, `cat $(printf .env)`) are unfolded and checked; a command whose program name is
  computed at run time asks. It asks for inline interpreter code (`python -c`, `node -e`, `perl -e`, `ruby -e`,
  `php -r`, `deno eval`…) that reaches the network, other programs or secret files; one-off git settings and git
  config keys that can run commands (`alias.*`, `core.hooksPath`, `core.sshCommand`, `credential.helper`…);
  wildcards that may match a secret file (`cat .e*`, `cat *.key`); `ssh`; `shred`, `truncate` and `: > file`;
  `curl -K/--config`; deploy, release and publish scripts (`npm run deploy`, `make release`…).
- Guard: asks before writing a file that runs commands later on its own: git hooks and `.git/config`, `.husky/`,
  CI workflows, `.claude/settings*.json`, `.claude/hooks|commands|agents/`, `.vscode/tasks|settings|launch.json`,
  `.pre-commit-config.yaml`, `.envrc`, `.npmrc`.
- Tests: 67 new cases, including ordinary commands and paths that must stay silent.

## 0.3.0 — 2026-11-07
- New `memory` skill and `skills/memory/scripts/yd_memory.py` (standard library, tested): multiple-choice answers
  recorded word for word from the transcript, conservation guard (nothing lost, shortened or rewritten without saying
  so), volumes for closed rows and old state entries (moved verbatim, verified), reference map with open items and ids
  defined nowhere, resume context after a compaction, completeness review, and three opt-in features: transcript
  backups before a compaction, a private journal outside the repository, a light copy for a claude.ai Project.
- `PreCompact` hook; the `SessionStart` hook gives the memory's resume context when the project has a memory config.
- `setup`, `session`, `log`, `close-step`, `milestone`, `decide`, the CLAUDE.md and state templates, README and
  PRIVACY updated accordingly. Decision records are titled `# D-NNNN — Title`.

## 0.2.2 — 2026-11-04
- PRIVACY.md (the plugin collects and sends nothing), and documentation, support, privacy policy and terms links
  in `plugin.json` for the directory listing.

## 0.2.1 — 2026-11-04
- README: states that `guard.py` names credential files only to block them, and that the tests use fake values
  and make no network call.

## 0.2.0 — 2026-11-04
- The plugin now sits at the repository root, as the Anthropic directory expects; hooks start through small shell
  launchers that pick a working Python (the Microsoft Store `python3` shortcut on Windows is skipped).
- Jurisdictions: `setup` asks where the owner, users, data and hosting are; `compliance` and `decide` use them, with
  official sources for 17 regions and international standards (`skills/compliance/references/regions.md`).
- `displayName`, icon, README section on what the plugin runs, changes and sends, and where it works.

## 0.1.0 — 2026-11-04
- First public version: 9 skills (setup, session, log, decide, story-to-tests, review, close-step, milestone,
  compliance), the `reviewer` subagent, guardrail and state re-injection hooks, three setup levels.
