#!/usr/bin/env sh
# PreToolUse: the learning guard (tools/guard.py). Denies git commit / push, asks before writes to student
# documents and to the learning project's code. Without a working Python it prints a visible warning and
# lets the tool call run (a failing hook would otherwise be silent).
payload="$(cat)"
# Cheap prefilter: Python starts only for a shell call that mentions git, or for an edit.
case "$payload" in
  *git*|*file_path*|*notebook_path*) ;;
  *) exit 0 ;;
esac
case "$0" in */*) dir="${0%/*}" ;; *) dir=. ;; esac
# `python3` on Windows may be the Microsoft Store stub, so each candidate must really run.
for p in python py python3; do
  if "$p" -c "import sys" >/dev/null 2>&1; then
    if ! printf '%s' "$payload" | "$p" -I "$dir/../tools/guard.py"; then
      printf '%s\n' '{"systemMessage": "learning guard crashed (tools/guard.py): run its tests, test_guard.py."}'
    fi
    exit 0
  fi
done
printf '%s\n' '{"systemMessage": "learning guard is OFF: no working Python (python / py / python3)."}'
exit 0
