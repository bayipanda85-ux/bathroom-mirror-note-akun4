"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one sticky-note line (1-140 characters) to /output/entry.txt:
a compliment, a mirror-only observation, and a small truce between them.
Deterministic, no network, no input files.
"""

import os

# Three beats, sticky-note style: kindness first, honesty second,
# then the line that lets both stand. The order is the joke: a plain
# compliment would be forgettable, and the spinach alone would sting.
# Environment overrides can restick the note with different beats;
# defaults are the entered line.
COMPLIMENT = os.environ.get("ENTRY_COMPLIMENT", "You look great.")
OBSERVATION = os.environ.get(
    "ENTRY_OBSERVATION", "Also, there's spinach in your teeth."
)
TRUCE = os.environ.get("ENTRY_TRUCE", "Both things can be true.")

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 140


def build_note() -> str:
    """Stick the three beats together into one line."""
    return " ".join([COMPLIMENT, OBSERVATION, TRUCE])


def validate(line: str) -> list[str]:
    """Gate rules: one non-blank line, 1-140 characters, clean UTF-8."""
    problems = []
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        problems.append(f"line is {len(line)} chars, outside {MIN_CHARS}-{MAX_CHARS}")
    if not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if any(ord(ch) < 32 for ch in line):
        problems.append("line contains control characters")
    line.encode("utf-8")
    return problems


def main() -> None:
    line = build_note()
    problems = validate(line)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
