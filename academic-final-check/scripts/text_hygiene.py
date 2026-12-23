#!/usr/bin/env python3
"""Read-only checker for suspicious text-level Unicode artifacts."""

from __future__ import annotations

import argparse
import sys
import unicodedata
from collections.abc import Iterable


EXPLICIT_SUSPICIOUS = {
    0x00AD,  # SOFT HYPHEN
    0x00A0,  # NO-BREAK SPACE
    0x180E,  # MONGOLIAN VOWEL SEPARATOR
    0x200B,  # ZERO WIDTH SPACE
    0x200C,  # ZERO WIDTH NON-JOINER
    0x200D,  # ZERO WIDTH JOINER
    0x2060,  # WORD JOINER
    0xFEFF,  # ZERO WIDTH NO-BREAK SPACE / BOM as content
}


def is_suspicious(character: str) -> bool:
    """Return whether character is an unnecessary invisible/control artifact."""
    code_point = ord(character)
    if code_point in EXPLICIT_SUSPICIOUS:
        return True
    if 0x202A <= code_point <= 0x202E:
        return True
    if 0x2066 <= code_point <= 0x2069:
        return True
    return unicodedata.category(character) == "Cc" and character not in "\n\r\t"


def location(text: str, index: int) -> tuple[int, int]:
    """Return the one-based line and column for an index in text."""
    line = text.count("\n", 0, index) + 1
    last_newline = text.rfind("\n", 0, index)
    column = index - last_newline
    return line, column


def findings(text: str) -> Iterable[tuple[int, int, int, str, str]]:
    """Yield index, line, column, code point, name, and category for findings."""
    for index, character in enumerate(text):
        if is_suspicious(character):
            line, column = location(text, index)
            code_point = f"U+{ord(character):04X}"
            name = unicodedata.name(character, "UNNAMED")
            yield index, line, column, code_point, name, unicodedata.category(character)


def read_text(path: str | None) -> str:
    """Read UTF-8 text from a file path or standard input without modifying it."""
    if path is None:
        return sys.stdin.read()
    with open(path, "r", encoding="utf-8", newline="") as source:
        return source.read()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Report suspicious invisible or control characters in UTF-8 text."
    )
    parser.add_argument("path", nargs="?", help="UTF-8 text file to inspect; omit for stdin")
    arguments = parser.parse_args()

    try:
        text = read_text(arguments.path)
    except (OSError, UnicodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2

    result = list(findings(text))
    if not result:
        print("CLEAN")
        return 0

    for index, line, column, code_point, name, category in result:
        print(
            f"index={index} line={line} column={column} "
            f"code_point={code_point} name={name} category={category} count=1"
        )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
