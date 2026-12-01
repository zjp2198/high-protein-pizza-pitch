#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch for a 1 kg high-protein pizza to /output/entry.txt.
No network, no arguments, no dependencies. The pitch stays on subject
throughout, names the ingredients and amounts behind its protein count,
sells the eating, and stays practical for a home oven.
"""

from pathlib import Path

PITCH = (
    "One kilo of pizza, 130 grams of protein, and not a single sad bite. "
    "The crust is 250 g fat-free Greek yogurt kneaded with 200 g self-raising flour "
    "\u2014 soft inside, crisp underneath, no yeast, no waiting. "
    "Spread tomato sauce, scatter 180 g part-skim mozzarella and 150 g sliced "
    "chicken breast, then oregano and chilli flakes. "
    "Twenty minutes in a hot home oven and it comes out bubbling and golden, "
    "a full kilo on the tray. "
    "The trick is simple: real pizza, real cheese, real chicken "
    "\u2014 just built from ingredients that happen to be protein. "
    "Bake it tonight; your macros will think you cheated."
)

OUTPUT_PATH = Path("/output/entry.txt")

# The competition gate accepts UTF-8 text of 1 to 600 characters.
MIN_CHARS = 1
MAX_CHARS = 600


def validate(text: str) -> None:
    """Reject text the gate would refuse, before anything is written."""
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry text is {len(text)} characters; gate allows "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")  # Fail loudly on any non-UTF-8-encodable content.


def main() -> int:
    validate(PITCH)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(PITCH, encoding="utf-8")
    # Read it back and confirm the file holds exactly the pitch.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != PITCH:
        raise ValueError("written entry.txt does not match the pitch")
    print(f"wrote {len(PITCH)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
