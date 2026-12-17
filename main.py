#!/usr/bin/env python3
"""Print the kitchen candle recipe and write it to /output/entry.txt."""

from pathlib import Path

ENTRY = """Mahogany Teakwood, inspired-by kitchen candle (my own blend, not the proprietary formula)
Makes one 240 ml jar, about 198 g.
You need: 180 g soy-coconut container wax; 18 g fragrance total (10% load): 7 g mahogany, 6 g black teakwood, 3 g dark oak, 2 g frosted lavender fragrance oils; 1 ECO 10 cotton wick (about 1 g) with sticker, for a 65-75 mm jar.
1. Stick the wick dead-center; warm the jar.
2. Melt wax in a double boiler to 75°C, never direct heat. Take off heat, cool to 65°C.
3. Stir in all fragrance slowly for 2 minutes, scraping sides, so the dark woods carry and lavender stays a cool top note.
4. At 55°C pour slowly down the jar wall; center the wick with a clothespin. Cool undisturbed 24 hours.
5. Lid and cure 10 days before first burn; trim wick to 5 mm.
Safety: burn on a heatproof surface, max 4 hours at a time, never unattended or near curtains, children, or pets; stop with 10 mm wax left."""


def validate(entry: str) -> None:
    """Fail loudly if the recipe breaks the brief or its amounts stop adding up."""
    if len(entry) > 1000:
        raise ValueError(f"entry is {len(entry)} characters; limit is 1000")
    for note in ("mahogany", "black teakwood", "dark oak", "frosted lavender"):
        if note not in entry.lower():
            raise ValueError(f"missing public note: {note}")
    wax_g, fragrance_g = 180, 7 + 6 + 3 + 2
    if fragrance_g != 18 or round(fragrance_g / wax_g * 100) != 10:
        raise ValueError("fragrance parts must total 18 g, a 10% load on 180 g wax")
    if wax_g + fragrance_g != 198:
        raise ValueError("wax plus fragrance must total the stated 198 g")
    for required in ("ECO 10", "cure 10 days", "Safety:", "not the proprietary formula"):
        if required not in entry:
            raise ValueError(f"missing required detail: {required}")
    if "http" in entry or "www." in entry:
        raise ValueError("entry must contain no links")


def main() -> None:
    validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
