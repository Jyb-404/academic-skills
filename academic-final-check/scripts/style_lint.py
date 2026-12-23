#!/usr/bin/env python3
"""Read-only editorial QA for high-confidence and review-only prose patterns.

This is not an AI detector. It reports deterministic pattern matches only.
Transition-overuse REVIEW findings require either one transition opening at least
three paragraphs, or four mechanical transition openings across the document.
Repeated-meta-opening REVIEW findings require at least three such openings.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class Finding:
    """One concise, non-contextual lint result."""

    severity: str
    rule_id: str
    start: int
    match: str
    count: int | None = None


HIGH_RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "META_WRAPPER",
        re.compile(
            r"\b(?:this finding|this comparison|this response|that response|"
            r"this answer|this example|this analysis|this discussion|this point|"
            r"this observation)\s+(?:show(?:s|ed)?|demonstrat(?:e|es|ed|ing)?|"
            r"reveal(?:s|ed|ing)?|refine(?:s|d|ing)?|highlight(?:s|ed|ing)?|"
            r"underscore(?:s|d|ing)?|add(?:s|ed|ing)?)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "LIMIT_WRAPPER",
        re.compile(
            r"\b(?:reveal(?:s|ed|ing)?|mark(?:s|ed|ing)?)\s+(?:another\s+)?"
            r"a\s+limit\b|\b(?:make(?:s)?|made|making)\s+(?:(?:this|the)\s+)?"
            r"limit(?:ation)?\s+clearer\b",
            re.IGNORECASE,
        ),
    ),
    (
        "EXPLICIT_META_SIGNPOST",
        re.compile(
            r"\bthe\s+(?:interviews|findings|results|responses|evidence)\s+"
            r"complicate(?:s|d)?\s+the\s+(?:readings|literature|analysis|"
            r"argument)\s+in\s+(?:two|three|four|\d+)\s+ways\b",
            re.IGNORECASE,
        ),
    ),
    (
        "EMPTY_IMPORTANCE",
        re.compile(
            r"\b(?:highlight(?:s|ed|ing)?|underscore(?:s|d|ing)?|"
            r"demonstrat(?:e|es|ed|ing)?)\s+the\s+"
            r"(?:importance|significance)\s+of\b",
            re.IGNORECASE,
        ),
    ),
    (
        "THROAT_CLEARING",
        re.compile(
            r"\bit\s+(?:is\s+important\s+to\s+note|is\s+worth\s+"
            r"(?:noting|mentioning)|should\s+be\s+noted|is\s+important\s+"
            r"to\s+remember)\s+that\b",
            re.IGNORECASE,
        ),
    ),
    (
        "DOUBLE_HEDGE",
        re.compile(
            r"\b(?:may\s+(?:potentially|possibly|perhaps)|might\s+(?:perhaps|"
            r"possibly|potentially)|could\s+(?:perhaps|potentially)(?:\s+perhaps)?)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "DEFENSIVE_DISCLAIMER",
        re.compile(
            r"\b(?:this\s+is\s+not\s+to\s+suggest\s+that|this\s+does\s+not\s+"
            r"necessarily\s+mean\s+that|this\s+should\s+not\s+be\s+taken\s+"
            r"to\s+mean\s+that|this\s+is\s+not\s+a\s+verified\s+description\s+of|"
            r"this\s+is\s+not\s+meant\s+to\s+suggest\s+that)\b",
            re.IGNORECASE,
        ),
    ),
)

REVIEW_RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "ABSTRACT_WRAPPER",
        re.compile(
            r"\b(?:has\s+layers|complex\s+(?:relationship|interplay|nature)|"
            r"nuanced\s+relationship|broader\s+(?:implications|significance))\b",
            re.IGNORECASE,
        ),
    ),
    (
        "META_SUBJECT",
        re.compile(
            r"\b(?:this distinction|these findings|these results|this result|"
            r"this comparison|this analysis|this discussion)\s+"
            r"(?:show(?:s|ed)?|demonstrat(?:e|es|ed|ing)?|reveal(?:s|ed|ing)?|"
            r"refine(?:s|d|ing)?|highlight(?:s|ed|ing)?|underscore(?:s|d|ing)?|"
            r"suggest(?:s|ed|ing)?|indicat(?:e|es|ed|ing)?|matter(?:s|ed|ing)?|"
            r"is\s+(?:central|important|significant)\s+to)\b",
            re.IGNORECASE,
        ),
    ),
)

TRANSITION = re.compile(r"^(Furthermore|Moreover|Additionally|However)\b", re.IGNORECASE)
META_OPENING = re.compile(
    r"^(This finding|This comparison|This response|These findings|This distinction)\b",
    re.IGNORECASE,
)


def read_text(path: str) -> str:
    """Read UTF-8 text from a path or standard input without modifying it."""
    if path == "-":
        return sys.stdin.buffer.read().decode("utf-8")
    with open(path, "r", encoding="utf-8", newline="") as source:
        return source.read()


def line_column(text: str, index: int) -> tuple[int, int]:
    """Return one-based source coordinates for an index."""
    line = text.count("\n", 0, index) + 1
    previous_newline = text.rfind("\n", 0, index)
    return line, index - previous_newline


def pattern_findings(text: str) -> list[Finding]:
    """Collect phrase-level HIGH and REVIEW matches."""
    result: list[Finding] = []
    for severity, rules in (("HIGH", HIGH_RULES), ("REVIEW", REVIEW_RULES)):
        for rule_id, pattern in rules:
            for match in pattern.finditer(text):
                result.append(Finding(severity, rule_id, match.start(), match.group(0)))
    return result


def paragraphs(text: str) -> list[tuple[int, str]]:
    """Return non-empty paragraphs with their absolute starting positions."""
    result: list[tuple[int, str]] = []
    for match in re.finditer(r"(?s)(?:^|\n\s*\n)(.*?)(?=\n\s*\n|\Z)", text):
        paragraph = match.group(1)
        content = re.search(r"\S", paragraph)
        if content is not None:
            result.append((match.start(1) + content.start(), paragraph[content.start() :]))
    return result


def summary_findings(text: str) -> list[Finding]:
    """Collect document-level REVIEW summaries for repeated paragraph openings."""
    transition_hits: list[tuple[int, str]] = []
    meta_hits: list[tuple[int, str]] = []
    for start, paragraph in paragraphs(text):
        transition = TRANSITION.match(paragraph)
        if transition is not None:
            transition_hits.append((start, transition.group(1)))
        meta = META_OPENING.match(paragraph)
        if meta is not None:
            meta_hits.append((start, meta.group(1)))

    result: list[Finding] = []
    transition_counts: dict[str, int] = {}
    for _, transition in transition_hits:
        transition_counts[transition.casefold()] = transition_counts.get(transition.casefold(), 0) + 1
    repeated_transition = next(
        (name for name, count in transition_counts.items() if count >= 3), None
    )
    if repeated_transition is not None:
        first = next(hit for hit in transition_hits if hit[1].casefold() == repeated_transition)
        result.append(Finding("REVIEW", "TRANSITION_OVERUSE", first[0], first[1], transition_counts[repeated_transition]))
    elif len(transition_hits) >= 4:
        first = transition_hits[0]
        result.append(Finding("REVIEW", "TRANSITION_OVERUSE", first[0], first[1], len(transition_hits)))

    if len(meta_hits) >= 3:
        first = meta_hits[0]
        result.append(Finding("REVIEW", "REPEATED_META_OPENING", first[0], first[1], len(meta_hits)))
    return result


def print_finding(text: str, finding: Finding) -> None:
    """Print only the stipulated concise finding fields."""
    line, column = line_column(text, finding.start)
    suffix = f' count={finding.count}' if finding.count is not None else ""
    print(
        f'{finding.severity} {finding.rule_id} line={line} col={column} '
        f'match="{finding.match}"{suffix}'
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Read-only deterministic editorial style lint for UTF-8 text."
    )
    parser.add_argument("path", help="UTF-8 text file to inspect, or - for standard input")
    arguments = parser.parse_args()
    try:
        text = read_text(arguments.path)
        findings = pattern_findings(text) + summary_findings(text)
    except (OSError, UnicodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    except Exception as error:  # Preserve the documented internal-error contract.
        print(f"ERROR: {error}", file=sys.stderr)
        return 2

    findings.sort(key=lambda finding: (finding.start, finding.severity, finding.rule_id))
    for finding in findings:
        print_finding(text, finding)
    high_count = sum(finding.severity == "HIGH" for finding in findings)
    review_count = len(findings) - high_count
    if not findings:
        print("CLEAN")
    print(f"SUMMARY HIGH={high_count} REVIEW={review_count}")
    return 1 if high_count else 0


if __name__ == "__main__":
    raise SystemExit(main())
