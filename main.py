"""Write a reusable product-photo prompt formula with one example.

The text is a fixed, deterministic string inside the competition gate
(1 to 780 characters, under 120 words): a fill-in template whose
slots lock lighting, background, camera angle, lens and style, plus
one filled example. It is written to /output/entry.txt, the path the
competition harness reads, creating the directory first so the
program does not depend on the current working directory.
"""

from pathlib import Path

TEXT = (
    "FORMULA: '[PRODUCT] centered on [SURFACE], [BACKGROUND], "
    "[LIGHTING], shot at [ANGLE] with [LENS], [STYLE], square "
    "crop, sharp label, true colors, soft shadow, no props, no "
    "text, no hands.' "
    "EXAMPLE: 'Matte black travel mug on brushed steel, seamless "
    "warm-grey backdrop, diffused window light from the left with "
    "a white fill card, 45-degree three-quarter view, 85mm lens, "
    "premium minimal e-commerce style, sharp logo, true colors, "
    "soft shadow, no props, no text, no hands.' Swap only the "
    "bracketed slots; keep light direction, angle and shadow fixed "
    "across a product line."
)


def check(text: str) -> str:
    """Fail loudly rather than emit text outside the gate."""
    if not 1 <= len(text) <= 780 or not text.strip():
        raise ValueError("text must be 1-780 characters")
    if len(text.split()) >= 120:
        raise ValueError("text must be under 120 words")
    return text


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(TEXT) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
