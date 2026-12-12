# SPDX-License-Identifier: MIT
"""Checks for the shipped late-excuse entry."""

from pathlib import Path

import main


def run() -> None:
    main.main()
    text = Path("/output/entry.txt").read_text(encoding="utf-8")
    assert text == main.EXCUSE
    assert 1 <= len(text) <= 81
    assert text.endswith("airborne")
    lowered = text.lower()
    for banned in ("wedding", "groom", "audience", "introduction", "turnstile", "coffee", "slip", "crossing guard", "stop sign"):
        assert banned not in lowered, banned
    print(f"gate ok: {len(text)} chars")


if __name__ == "__main__":
    run()
