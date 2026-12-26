#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
# You Decide: runs state_context.py with the first Python 3.8+ found (python3, py -3, python; py -3 first on Windows).
# The Microsoft Store "python3" shortcut on Windows fails the probe and is skipped.
# No network access, no package install. With no Python available, the hook makes no decision.
case "$(uname -s 2>/dev/null)" in  # on Windows the launcher answers first: one probe instead of two at every call
  MINGW*|MSYS*|CYGWIN*) set -- "py -3" python python3 ;;
  *) set -- python3 "py -3" python ;;
esac
for interpreter in "$@"; do
  if $interpreter -c "import sys; sys.exit(sys.version_info < (3, 8))" </dev/null >/dev/null 2>&1; then
    exec $interpreter "${CLAUDE_PLUGIN_ROOT}/hooks/state_context.py"
  fi
done
exit 0
