#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""You Decide: resume context at every session start: new, resumed or forked session, /clear, compaction (SessionStart).

With project memory configured (docs/memory/config.json), gives the memory skill's resume text: the state file, the
open rows of the logs and the last questions and answers, after recording any new answer from the transcript.
Without it, gives the first 150 lines of docs/state.md. Prints nothing when neither exists, or when a new session
opens in a project that does not use the method. A cut text says so. Standard library only.
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import sys
from pathlib import Path

MAX_CHARS = 9_800  # Claude Code replaces a hook context over 10,000 characters by a 2,000-character preview
CUT = "\n\n[Cut here to fit the hook limit: read docs/state.md in full before acting.]"
MEMORY = Path(__file__).resolve().parents[1] / "skills" / "memory" / "scripts"


def uses_method(root: Path) -> bool:
    """True when setup ran here: another project may have a docs/state.md of its own."""
    if (root / "docs" / "memory" / "config.json").is_file():
        return True
    guide = root / "CLAUDE.md"
    return guide.is_file() and "you-decide" in guide.read_text(encoding="utf-8", errors="replace").lower()


def fit(head: str, body: str) -> str:
    room = MAX_CHARS - len(head)
    return head + (body if len(body) <= room else body[: room - len(CUT)] + CUT)


def context_for(root: Path, transcript: str | None, source: str = "compact") -> str:
    if (root / "docs" / "memory" / "config.json").is_file():
        try:
            sys.path.insert(0, str(MEMORY))
            import yd_memory  # type: ignore

            with contextlib.redirect_stdout(io.StringIO()):  # the hook's stdout must hold only its JSON
                cfg = yd_memory.load_config(root)
                if source != "compact":  # the last answers are in the transcript of the session before this one
                    with contextlib.suppress(OSError, ValueError):
                        yd_memory.capture_qa(root, cfg, yd_memory.project_transcripts(root)[-3:])
                return yd_memory.resume_text(root, cfg, Path(transcript) if transcript else None)
        except Exception as error:  # a malformed memory config falls back to the plain state file
            print(f"you-decide: memory resume unavailable ({error})", file=sys.stderr)
    state = root / "docs" / "state.md"
    if not state.is_file():
        return ""
    return "\n".join(state.read_text(encoding="utf-8", errors="replace").splitlines()[:150])


def main() -> int:
    try:
        raw = sys.stdin.buffer.read().decode("utf-8", "replace")
        event = json.loads(raw) if raw.strip() else {}
        root = Path(os.environ.get("CLAUDE_PROJECT_DIR") or event.get("cwd") or os.getcwd())
        source = event.get("source", "session start")
        if source in ("startup", "resume", "fork") and not uses_method(root):
            return 0
        body = context_for(root, event.get("transcript_path"), source)
        if not body.strip():
            return 0
        head = (f"You Decide: project state injected (source: {source}). Resume from it (skills `session` and "
                "`memory`); search other files instead of reading them in full.\n\n")
        context = fit(head, body)
        sys.stdout.write(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart",
                                                            "additionalContext": context}}))
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
