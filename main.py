#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — writes the single upgrade sentence to entry.txt."""

import os
import sys

# 终稿句：一句生动的话，点名单个最佳真实升级（黑蒜油）。
ENTRY_TEXT = (
    "Stir black garlic oil — garlic fried low until mahogany-dark — "
    "through the instant noodles, and the flat broth turns smoky, "
    "bittersweet and glossy, clinging to every strand."
)

MAX_CHARS = 180


def check_sentence(text: str) -> None:
    """自检：1–180 字符、单行、单个句末标点。"""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"sentence length {len(text)} outside 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("sentence must be a single line")
    terminators = sum(text.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or not text.endswith((".", "!", "?")):
        raise ValueError("sentence must end with exactly one sentence terminator")
    text.encode("utf-8")


def resolve_target() -> str:
    return os.environ.get("ENTRY_PATH", "/output/entry.txt")


def write_entry(text: str) -> str:
    payload = text + "\n"
    target = resolve_target()
    try:
        parent = os.path.dirname(target)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
        return target
    except OSError:
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"
        )
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
        return fallback


def main() -> int:
    sentence = ENTRY_TEXT.strip()
    check_sentence(sentence)
    written_to = write_entry(sentence)
    print(written_to)
    return 0


if __name__ == "__main__":
    sys.exit(main())
