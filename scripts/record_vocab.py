#!/usr/bin/env python3
"""Append English vocabulary entries to a dated Markdown log."""

from __future__ import annotations

import argparse
from datetime import date as current_date
from pathlib import Path
import re


DEFAULT_FILE = Path("/home/jason.mei/study/English/vocabulary.md")
HEADER = (
    "# English Vocabulary Log\n\n"
    "记录由 `english-vocabulary-log` skill 维护。每条保留日期、词语、中文意义、读音音标和当前语境例句。\n"
)


def _normalize(value: str) -> str:
    """Collapse whitespace and escape Markdown table-like separators."""
    return " ".join(value.strip().split()).replace("|", "\\|")


def _render_entry(word: str, meaning: str, ipa: str, context: str) -> str:
    return (
        f"- **{_normalize(word)}** `{_normalize(ipa)}`：{_normalize(meaning)}\n"
        f"  - 语境例句：{_normalize(context)}\n"
    )


def _ensure_base_document(text: str) -> str:
    if text.strip():
        return text
    return HEADER


def record_entry(
    *,
    file_path: str | Path,
    date: str,
    word: str,
    meaning: str,
    ipa: str,
    context: str,
) -> None:
    path = Path(file_path).expanduser()
    path.parent.mkdir(parents=True, exist_ok=True)

    text = path.read_text(encoding="utf-8") if path.exists() else ""
    text = _ensure_base_document(text).rstrip() + "\n"

    section_header = f"## {date}\n\n"
    entry = _render_entry(word, meaning, ipa, context)

    if section_header not in text:
        text = text.rstrip() + f"\n\n{section_header}{entry}"
        path.write_text(text, encoding="utf-8")
        return

    section_start = text.index(section_header) + len(section_header)
    next_section = re.search(r"\n## \d{4}-\d{2}-\d{2}\n", text[section_start:])
    section_end = (
        section_start + next_section.start()
        if next_section is not None
        else len(text)
    )

    before = text[:section_end].rstrip()
    after = text[section_end:].lstrip("\n")
    text = before + "\n\n" + entry
    if after:
        text += "\n" + after

    path.write_text(text, encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Append a vocabulary entry to /home/jason.mei/study/English/vocabulary.md.",
    )
    parser.add_argument("--file", default=str(DEFAULT_FILE), help="Markdown file to update")
    parser.add_argument("--date", default=current_date.today().isoformat())
    parser.add_argument("--word", required=True)
    parser.add_argument("--meaning", required=True)
    parser.add_argument("--ipa", required=True)
    parser.add_argument("--context", required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    record_entry(
        file_path=args.file,
        date=args.date,
        word=args.word,
        meaning=args.meaning,
        ipa=args.ipa,
        context=args.context,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
