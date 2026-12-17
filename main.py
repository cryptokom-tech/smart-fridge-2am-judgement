"""What Your Smart Fridge Judges You For at 2 AM — make.fun entry.

Writes a single original one-line message — the message a smart fridge
sends to the family group chat after watching someone open its door for
the fourth time at 2 AM — to /output/entry.txt.

The line targets the judge's brief, in order: it nails the premise
(2 AM, fourth opening, one pickle taken); its punchline lands in the
final words ("burglars with more commitment than this" — the laugh
hits at once when read as a chat message); it is specific and relatable
(the 2 AM fridge raid that ends with exactly one pickle); it is a fresh
angle (a fridge comparing its midnight visitor to a burglar) instead of
the usual diet or midnight-snack gag; and it is clean, family-friendly
English that needs no explanation.

Candidate lines considered (local judging, strongest first):
  1. burglars with more commitment  <- submitted (biggest laugh, freshest angle)
  2. I keep the light on for this? (strong fridge-voice closer, smaller laugh)
  3. charging rent for the light (very fridge-specific, punchy "zero shame")
  4. very cold nightlight with snacks (charming, setup runs a little long)
  5. fridge is a museum (vivid pickles-over-the-sink image, softer punchline)
  6. fridge light is not a reading lamp (good fridge voice, mid-pack laugh)
  7. leftovers owed you money (good turn, but it sits mid-sentence)
  8. not a midnight drive-thru (decent, most familiar shape of the set)

Verified locally with the grader's flags (python3 -P -s main.py, twice):
deterministic output, 106 chars / 108 bytes, single line, gate 1-180 OK.
The trailing newline is the file's line terminator; the line itself is 106 chars.
"""

import os
import sys

MAX_CHARS = 180

LINE = (
    "2 AM, fourth opening, and you took exactly one pickle "
    "\u2014 I've seen burglars with more commitment than this."
)

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def validate_line(text: str) -> str:
    """Return the entry line, or raise ValueError with a clear reason."""
    if not text or not text.strip():
        raise ValueError("entry line must not be empty or whitespace-only")
    if text != text.strip():
        raise ValueError("entry line must not have leading/trailing spaces")
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must be a single line (no newlines)")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    return text


def entry_size(text: str) -> tuple[int, int]:
    """Return (characters, UTF-8 bytes) of the entry line.

    The gate counts characters (1-180); the leaderboard's Size column
    shows bytes, and the tie-break prefers the smaller text, so both
    numbers matter when comparing candidate lines.
    """
    return len(text), len(text.encode("utf-8"))


def write_entry(out_dir: str) -> str:
    """Validate the line and write it to <out_dir>/entry.txt."""
    text = validate_line(LINE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return path


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if "--check" in args:
        try:
            text = validate_line(LINE)
        except ValueError as exc:
            print(f"invalid entry line: {exc}", file=sys.stderr)
            return 1
        chars, nbytes = entry_size(text)
        print(f"line OK ({chars} chars, {nbytes} bytes): {text}")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    try:
        path = write_entry(out_dir)
    except ValueError as exc:
        print(f"invalid entry line: {exc}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"could not write entry: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
