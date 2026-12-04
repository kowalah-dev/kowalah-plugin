#!/usr/bin/env python3
"""Fail if any skill's SKILL.md header (frontmatter) isn't safe YAML.

Microsoft 365 refuses the whole app package over one bad header ("While
scanning a plain scalar value, found invalid mapping"), and Claude loads such a
skill with no description. The usual cause is an unquoted value containing
": ", which YAML reads as a second key.

Standard library only, so it runs wherever package.sh runs. It is stricter
than YAML: every header line must be `key: value` on one line, and an unquoted
value may not contain ": " or " #", or start with a YAML indicator character.
Quote the value, or reword it, to pass.

    python3 scripts/check-skill-headers.py [skills-dir]
"""
import pathlib
import re
import sys

REQUIRED = {"name", "description"}
INDICATORS = tuple("[]{}&*!|>'\"%@`#,?:-")


def problems(path: pathlib.Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        yield "no header: the file must start with a --- line"
        return
    end = text.find("\n---", 4)
    if end == -1:
        yield "header never closes with a --- line"
        return
    keys = set()
    for n, line in enumerate(text[4:end].split("\n"), start=2):
        if not line.strip():
            continue
        m = re.fullmatch(r"([A-Za-z][\w-]*):(?: (.*))?", line)
        if not m:
            yield f"line {n}: expected `key: value` on one line"
            continue
        key, value = m.group(1), (m.group(2) or "").strip()
        keys.add(key)
        if not value:
            yield f"line {n}: {key} is empty"
        elif value[0] in "'\"":
            if len(value) < 2 or value[-1] != value[0]:
                yield f"line {n}: {key} opens a quote it doesn't close"
        elif value.startswith(INDICATORS):
            yield f"line {n}: {key} starts with {value[0]!r}; quote the value"
        elif ": " in value or " #" in value or value.endswith(":"):
            bad = ": " if ": " in value else (" #" if " #" in value else ":")
            yield f"line {n}: {key} contains {bad.strip()!r} unquoted; quote or reword it"
    for key in sorted(REQUIRED - keys):
        yield f"missing {key}"


def main() -> int:
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "skills")
    files = sorted(root.glob("*/SKILL.md"))
    if not files:
        print(f"no skills found under {root}", file=sys.stderr)
        return 1
    failed = 0
    for f in files:
        for p in problems(f):
            print(f"{f}: {p}", file=sys.stderr)
            failed += 1
    if failed:
        return 1
    print(f"{len(files)} skill headers OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
