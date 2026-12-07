"""Entry for "Your Cat's Name and Why It's Called That: One Line".

Design: one plain-text line giving the cat's name, Pickles, and the real
story behind it — on his first night home he stole a dill pickle off the
plate, dragged it under the couch, and guarded it for three days. The
name comes from the object of the theft, and the reason paints this
specific cat in one stroke: a thief who guards his prize. The line is
written verbatim to <output>/entry.txt (1-280 characters, UTF-8).
"""

import os

LINE = (
    "Pickles \u2014 named the night he stole a dill pickle off my plate, "
    "dragged it under the couch, and guarded it for three days."
)


def validate_line(line: str) -> str:
    """Reject control characters and enforce the 1-280 character gate."""
    if not 1 <= len(line) <= 280:
        raise ValueError("entry line must be 1-280 characters")
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in line):
        raise ValueError("entry line must not contain control characters")
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate_line(LINE))


if __name__ == "__main__":
    main()
