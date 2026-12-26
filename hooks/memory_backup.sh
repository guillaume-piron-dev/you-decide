#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
# You Decide: before a compaction, runs the memory script's PreCompact entry point with the first Python 3.8+ found.
# It does nothing unless the project has docs/memory/config.json. No network access, no package install.
case "$(uname -s 2>/dev/null)" in  # on Windows the launcher answers first: one probe instead of two at every call
  MINGW*|MSYS*|CYGWIN*) set -- "py -3" python python3 ;;
  *) set -- python3 "py -3" python ;;
esac
for interpreter in "$@"; do
  if $interpreter -c "import sys; sys.exit(sys.version_info < (3, 8))" </dev/null >/dev/null 2>&1; then
    exec $interpreter "${CLAUDE_PLUGIN_ROOT}/skills/memory/scripts/yd_memory.py" hook-precompact
  fi
done
exit 0
