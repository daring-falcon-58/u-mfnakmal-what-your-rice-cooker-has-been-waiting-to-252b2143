"""What Your Rice Cooker Has Been Waiting to Say.

Writes one line — the thing a rice cooker finally says after nine years on
the counter, watching its person thank every other appliance by name — to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets
it). The line is a fixed, hand-written sentence chosen by structured scoring
of 36 candidates against the published judge brief (machine voice, real
laugh, one specific nightly detail, twist in the last words, clean read);
see README.md for the method and the scores.

The line: one concrete image (thanking the microwave and the kettle) + the
twist in the final words (after nine years its name is still "the rice
thing").
"""

import os

ENTRY = 'You thank the microwave. You thank the kettle. Nine years, and my name is still "the rice thing".'

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters, not
# only white space — and exactly ONE line, since the bounty judges a single
# line and nothing else. Fail loudly here rather than shipping an invalid entry.
MAX_CHARS = 140
if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
    raise ValueError(f"ENTRY is {len(ENTRY)} chars; gate requires 1-{MAX_CHARS} non-blank")
if "\n" in ENTRY or "\r" in ENTRY:
    raise ValueError("ENTRY must be a single line")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Write-back verification: what the grader reads must be byte-identical
    # to ENTRY. Deterministic by construction — a constant string, no input,
    # no randomness, no clock, no network — two runs produce the same bytes.
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("entry.txt does not match ENTRY byte for byte")


if __name__ == "__main__":
    main()
