#!/usr/bin/env python3
# A houseplant with a long memory keeps one weekly appointment.
# Output gate: UTF-8, 1-200 characters including the newline.
"""Emit the plant's note about the Tuesday it was almost watered."""
from os import environ, makedirs
from os.path import join

APPOINTMENT = (
    "I remember the Tuesday you almost watered me; my driest leaf "
    "still keeps that appointment, in case you ever feel like keeping it too."
)


def main() -> None:
    rendered = APPOINTMENT + "\n"
    length = len(rendered)
    assert 1 <= length <= 200, length
    folder = environ.get("OUTPUT_DIR", "/output")
    makedirs(folder, exist_ok=True)
    with open(join(folder, "entry.txt"), "w", encoding="utf-8") as sink:
        sink.write(rendered)


if __name__ == "__main__":
    main()
