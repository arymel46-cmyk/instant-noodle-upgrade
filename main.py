#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — writes one sentence (<=180 chars) to /output/entry.txt."""
import os
import sys

LINE = (
    "Halve a six-minute soy-marinated egg over the noodles — its jammy golden "
    "yolk melts into the steaming broth, turning a 50-cent packet into a ramen-shop "
    "bowl worth queuing for."
)


def main() -> int:
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars, gate is 1-180"
    assert text == text.strip() and "\n" not in text
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
