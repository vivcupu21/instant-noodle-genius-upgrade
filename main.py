#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes one plain-text sentence (at most 180 characters) describing the
single best real-world upgrade that turns a packet of instant noodles
into a restaurant-grade bowl. The program writes the sentence to
``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (default ``/output``).

Stdlib only. No network, no extra files, no input besides the sentence
below.
"""

import os

ENTRY = (
    "Drop a jammy six-minute egg onto the steaming noodles so its golden "
    "yolk spills into the broth, turning a cheap packet into silky, "
    "restaurant-grade ramen."
)

MAX_CHARS = 180


def main():
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit("entry must be 1-180 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)
    print("chars: %d" % len(text))


if __name__ == "__main__":
    main()
