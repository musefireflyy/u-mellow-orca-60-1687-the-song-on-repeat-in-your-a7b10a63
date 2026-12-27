"""Song on Repeat: the track that never left the headphones."""

import os

LINE = (
    "'Mr. Brightside' by The Killers — nine years on repeat, "
    "and I still brace for that first guitar riff like it knows "
    "exactly who I was texting in 2017."
)


def main():
    # Replay number ten thousand, still braced for that riff.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
