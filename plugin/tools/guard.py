"""PreToolUse guard of the learning plugin: the rules that must hold even when the mentor forgets them.

- `git commit` / `git push` in Bash or PowerShell -> deny (RULES: the student commits and pushes). One
  exception: `git -C <learning-kit> commit -m "..."` as the whole command, when every staged file is
  course documentation (DOCUMENT below). Push is always denied.
- Edit / Write / MultiEdit / NotebookEdit of a student document (`<data>/docs/`) -> ask (RULES 17).
- The same tools on a file of the learning project itself -> ask (a shown solution is not a request to
  write it into the project). `CLAUDE.local.md`, `.claude/` and `.git/` of the project are allowed.
- In auto / bypassPermissions / dontAsk mode those edits are denied instead: a hook's ask is resolved there
  without a prompt. The student allows an edit by switching the session to the Ask mode.

Paths come from `CLAUDE.local.md` (`data:` line) in the project root, found from the hook's `cwd`.
No such file -> not a learning project, no decision. Shell writes (`sed -i`, `Set-Content`) are not seen:
this is a reminder at the moment of the edit, not a sandbox.

Prints one hook JSON object or nothing, and always exits 0 (a crash becomes a visible systemMessage).
"""
import json
import os
import re
import subprocess
import sys

# git [global options] commit|push. Global options may carry a value (-C <path>, -c <key=value>).
GIT_WRITE = re.compile(
    r"""(?<![\w.-])git(?:\.exe)?"?"""
    r"""(?:\s+(?:-[Cc]\s+(?:"[^"]*"|'[^']*'|\S+)|--?[\w-]+(?:=\S+)?))*"""
    r"""\s+(commit|push)(?![\w-])""",
    re.IGNORECASE)
# The only commit form that may pass: one command, -m messages only, nothing the shell would expand.
DOCS_COMMIT = re.compile(
    r"""git\s+-C\s+(?:"([^"$`]+)"|'([^']+)'|([^\s"'$`;&|<>()]+))\s+commit"""
    r"""(?:\s+-m\s+(?:"[^"$`\\]*"|'[^']*'))+""")
DOCUMENT = re.compile(r'projects/[^/]+/(?:docs/.+|state)\.md|student/profile\.md')
SHELL_TOOLS = {'Bash', 'PowerShell'}
EDIT_TOOLS = {'Edit', 'Write', 'MultiEdit', 'NotebookEdit'}
PROJECT_ALLOWED = ('CLAUDE.local.md', '.claude', '.git')
# Modes where a hook's `ask` does not reach the user: there the guarded edit becomes a deny.
NO_PROMPT_MODES = {'auto', 'bypassPermissions', 'dontAsk'}


def norm(path):
    return os.path.normcase(os.path.normpath(os.path.abspath(path)))


def inside(path, root):
    path, root = norm(path), norm(root)
    try:
        return os.path.commonpath([path, root]) == root
    except ValueError:  # different drives on Windows
        return False


def read_local(folder):
    """`key: value` lines of <folder>/CLAUDE.local.md, or None when the file is missing."""
    try:
        with open(os.path.join(folder, 'CLAUDE.local.md'), encoding='utf-8') as file:
            text = file.read()
    except OSError:
        return None
    values = {}
    for line in text.splitlines():
        key, sep, value = line.partition(':')
        # A Windows path value has its own colon (F:\...), so split on the first one only.
        if sep and key.strip() and value.strip():
            values.setdefault(key.strip().lower(), value.strip())
    return values


def find_project(cwd):
    """(project root, data dir) of the nearest folder up from cwd whose CLAUDE.local.md has `data:`."""
    folder = norm(cwd)
    while True:
        values = read_local(folder)
        if values and values.get('data'):
            return folder, values['data']
        parent = os.path.dirname(folder)
        if parent == folder:
            return None, None
        folder = parent


def git_lines(repo, *args):
    result = subprocess.run(['git', '-C', repo, '-c', 'core.quotepath=off', *args],
                            capture_output=True, encoding='utf-8', timeout=10)
    return result.stdout.splitlines() if result.returncode == 0 else []


def is_docs_commit(command, cwd):
    """True when the whole command commits only staged documentation of the learning-kit repository."""
    match = DOCS_COMMIT.fullmatch(command.strip())
    if not match:
        return False
    repo = os.path.join(cwd, match.group(1) or match.group(2) or match.group(3))
    root = git_lines(repo, 'rev-parse', '--show-toplevel')
    if not root or not os.path.isfile(os.path.join(root[0], 'plugin', 'RULES.md')):
        return False
    staged = git_lines(repo, 'diff', '--cached', '--name-only', '--no-renames')
    return bool(staged) and all(DOCUMENT.fullmatch(path) for path in staged)


def decide(payload):
    """(decision, reason) for one PreToolUse payload, or None."""
    tool = payload.get('tool_name', '')
    tool_input = payload.get('tool_input') or {}
    if tool in SHELL_TOOLS:
        command = tool_input.get('command') or ''
        match = GIT_WRITE.search(command)
        if match and not is_docs_commit(command, payload.get('cwd') or os.getcwd()):
            return ('deny', f'learning: git {match.group(1).lower()} runs only the student. '
                            'Give the ready git add / git commit / git push commands in chat instead.')
        return None
    if tool not in EDIT_TOOLS:
        return None
    target = tool_input.get('file_path') or tool_input.get('notebook_path')
    cwd = payload.get('cwd') or os.getcwd()
    if not target:
        return None
    project, data = find_project(cwd)
    if not project:
        return None
    target = os.path.join(cwd, target)  # an absolute target stays as it is
    if inside(target, os.path.join(data, 'docs')):
        return guarded_edit(payload, 'learning: це документ студента (RULES 17). Писати сюди лише на твоє '
                                     'конкретне прохання')
    if inside(target, project):
        relative = os.path.relpath(norm(target), norm(project))
        first = relative.split(os.sep)[0]
        if any(first == os.path.normcase(name) for name in PROJECT_ALLOWED):
            return None
        return guarded_edit(payload, f'learning: правка коду твого проєкту ({relative}). Показане рішення '
                                     'не означає дозволу вписати його')
    return None


def guarded_edit(payload, reason):
    """ask, or deny in a mode that resolves a hook's ask without a prompt (seen live in auto, 2026-11-18)."""
    if payload.get('permission_mode') in NO_PROMPT_MODES:
        return ('deny', f'{reason}. Mode {payload["permission_mode"]} does not show this prompt, so the edit '
                        'is blocked. Ask the student in chat; to allow it they switch the session to the Ask '
                        'permission mode and you retry.')
    return ('ask', f'{reason} — дозволити?')


def main():
    try:
        payload = json.loads(sys.stdin.buffer.read().decode('utf-8') or '{}')
        result = decide(payload)
    except Exception as error:  # never block or fail silently: say it once in the chat
        print(json.dumps({'systemMessage': f'learning guard failed: {type(error).__name__}: {error}'}))
        return 0
    if result:
        decision, reason = result
        print(json.dumps({'hookSpecificOutput': {
            'hookEventName': 'PreToolUse',
            'permissionDecision': decision,
            'permissionDecisionReason': reason}}))  # ASCII escapes: a Windows pipe is cp1252, not UTF-8
    return 0


if __name__ == '__main__':
    sys.exit(main())
