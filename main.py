"""Write the one-line entry for this make.fun Mini to /output/entry.txt.

Stdlib only. No network, no clock, no reads outside this file.
"""

from pathlib import Path

# One line, at most 20 words: dry complaint, fresh image, strongest word last — no recycled plant joke, no cute plea.
ENTRY = "Seven days, no water, and my leaves are already auditioning for autumn. Even the cactus looks worried."

OUT = Path("/output/entry.txt")


def main() -> None:
    """Write ENTRY to OUT, creating the output directory if needed."""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
