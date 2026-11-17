"""Learning course style checks for fenced C# examples (warnings only).

Console.WriteLine is allowed (RULES: code block, then a separate output block), so it is not checked.
"""
import re

# Mask non-code while retaining offsets/newlines for diagnostics. Order matters:
# comments and complete string/character literals must be consumed before tokens.
TOKEN = re.compile(
    r'/\*[\s\S]*?\*/|//[^\n]*'
    r'|(?P<raw>\$*"{3,})[\s\S]*?(?<!")"{3,}'
    r'|(?:\$@|@\$|@)"(?:""|[^"])*"'
    r'|\$?"(?:\\[\s\S]|[^"\\])*"'
    r"|'(?:\\[\s\S]|[^'\\])*'"
    r'|@?[A-Za-z_]\w*|[^\s]'
)
FENCE = re.compile(r'^ {0,3}(`{3,}|~{3,})(.*)$')
# `var name` and `var (a, b)` declarations. An anonymous type (`var x = new { ... }`) is the allowed exception.
VAR = re.compile(r'(?<![\w@.])var\s+(?:@?[A-Za-z_]\w*\s*(?:=(?!\s*new\s*\{)|;|,|\)|\bin\b)|\()')


def code_only(code):
    parts = []
    for match in TOKEN.finditer(code):
        token = match.group()
        if token.startswith(('//', '/*', '"', "'", '$', '@"')):
            parts.append((match.start(), match.end()))
    chars = list(code)
    for start, end in parts:
        for i in range(start, end):
            if chars[i] != '\n':
                chars[i] = ' '
    return ''.join(chars)


def snippets(text):
    """Yield (first code line, source); honor other fences and matching closers."""
    fence = None
    lines = []
    for number, line in enumerate(text.splitlines(keepends=True), 1):
        match = FENCE.match(line)
        if fence is None:
            if match:
                marker, info = match.groups()
                fence = (marker[0], len(marker), info.strip().lower() in ('csharp', 'cs', 'c#'))
                start = number + 1
                lines = []
        elif match and match[1][0] == fence[0] and len(match[1]) >= fence[1] and not match[2].strip():
            if fence[2]:
                yield start, ''.join(lines)
            fence = None
        else:
            lines.append(line)
    if fence and fence[2]:
        yield start, ''.join(lines)


def snippet_checks(skill_dirs, report):
    for directory in sorted(skill_dirs):
        root = directory.parent.parent.parent
        for path in sorted(directory.rglob('*.md')):
            for first_line, source in snippets(path.read_text(encoding='utf-8')):
                code = code_only(source)
                for match in VAR.finditer(code):
                    line = first_line + code.count('\n', 0, match.start())
                    report('WARN', f'{path.relative_to(root).as_posix()}:{line}',
                           'C# snippet uses var as a declared type; use an explicit type')


def main(argv=None):
    """Run the snippet checks over plugin skills (default) or the given skill directories."""
    import sys
    from pathlib import Path
    args = sys.argv[1:] if argv is None else argv
    dirs = [Path(a).resolve() for a in args] or [
        p for p in (Path(__file__).resolve().parents[1] / 'skills').iterdir() if p.is_dir()]
    found = []
    snippet_checks(dirs, lambda level, where, message: found.append(f'{level} {where}: {message}'))
    print('\n'.join(found) or f'lint: no warnings in {len(dirs)} skill folders')
    return 1 if found else 0


if __name__ == '__main__':
    raise SystemExit(main())
