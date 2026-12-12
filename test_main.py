# SPDX-License-Identifier: MIT
"""Checks for the shipped late-excuse entry."""

from pathlib import Path as _Path

import main as _entry


def run() -> None:
    _entry.main()
    shipped = _Path("/output/entry.txt").read_text(encoding="utf-8")
    assert shipped == _entry.EXCUSE
    assert 1 <= len(shipped) <= 81
    assert shipped.endswith("airborne")
    text = shipped.lower()
    for banned in ("wedding", "groom", "audience", "introduction", "turnstile", "coffee", "slip", "crossing guard", "stop sign"):
        assert banned not in text, banned
    print(f"gate ok: {len(shipped)} chars")


if __name__ == "__main__":
    run()
