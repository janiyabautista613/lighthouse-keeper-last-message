"""The Lighthouse Keeper's Last Message.

Writes the keeper's final message to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

TEXT = (
    "Whoever finds this: tonight is my last watch. Forty-one years I kept "
    "the lamp turning, and the sea took my wife, my son, my name \u2014 but "
    "never a ship. The log is true, every storm of it. I have left the light "
    "burning for you, the wick trimmed, the lens clean. I am going down to "
    "the water now, to join the ones it kept. Keep the lamp lit. I was never "
    "alone up here \u2014 the sea was always talking, and at last I am going "
    "down to answer."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
