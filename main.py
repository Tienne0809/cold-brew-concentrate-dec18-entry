#!/usr/bin/env python3
"""Cold brew concentrate formula, 1:8 steep diluted 1:1."""
import os

LINE = (
    "100g coarse coffee (sea-salt) + 800g water at 20°C (1:8) in a jar; "
    "stir out dry pockets, lid, steep 16h. Paper-filter, never squeeze; "
    "dilute 1:1 over ice, pinch salt per cup."
)


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    try:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
