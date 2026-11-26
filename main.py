#!/usr/bin/env python3
"""Rename the Planet — Saturn becomes 'The Hoarder'.

Saturn keeps 146 moons and a ring of junk it swears it still needs,
so the new name writes itself.
"""

from pathlib import Path

PLANET = "Saturn"
NEW_NAME = "The Hoarder"
WHY = "it keeps 146 moons and a ring of junk it swears it still needs"
OUT_FILE = Path("/output/entry.txt")


def build_entry(planet, new_name, why):
    """One line: the rename plus the why, in the same breath."""
    return f"Rename {planet} '{new_name}' — {why}."


def validate(entry):
    """The gate: one line, 1-200 chars, names the planet, carries its why.

    The judge weighs, in order: the rename plus the why in one line,
    the joke landing on first read, the why leaning on this planet's
    own traits (146 moons, icy rings), freshness, and tight wording.
    A line with a newline in it is two lines, not one — refuse it.
    """
    if not entry or entry.isspace():
        raise SystemExit("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if len(entry) > 200:
        raise SystemExit("entry must be under 200 characters")
    if PLANET not in entry or NEW_NAME not in entry:
        raise SystemExit("entry must name the planet and its new name")
    if WHY not in entry:
        raise SystemExit("entry must carry the why in the same breath")
    return entry


def run():
    entry = validate(build_entry(PLANET, NEW_NAME, WHY))
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(entry, encoding="utf-8")


run()
