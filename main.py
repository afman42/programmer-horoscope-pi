"""Funniest One-Line Programmer Horoscope — writes the entry line to entry.txt."""

import os

# Refinement pass: "returns" reads faster than "comes back", and the
# punch now sits on the final three words without extra setup.
LINE = (
    "Scorpio rising, on-call descending: the flaky test you muted in March "
    "returns tonight at 03:00, wearing a P1 and your full name."
)


def shorten(text: str) -> str:
    """Trim trailing clauses until the line fits the 160-character gate."""
    while len(text) > 160 and "," in text:
        text = text.rsplit(",", 1)[0].rstrip(" ,.;:")
    return text.strip()


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    text = shorten(LINE.strip())
    assert 1 <= len(text) <= 160, len(text)

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(len(text))


if __name__ == "__main__":
    main()
