# SPDX-License-Identifier: MIT
"""Print the single late-excuse sentence for the judge."""

from pathlib import Path as _Path

EXCUSE = "Sorry I'm late — they mistook me for the pilot, so I had to get everyone airborne"


def main() -> None:
    destination = _Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
