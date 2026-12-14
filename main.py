"""The funniest excuse you overslept with: a one-line entry (113 characters).

The excuse is a chain reaction the reader can picture in one pass: the
6 a.m. robot vacuum snags the phone charger and drags the still-ringing
phone under the sofa, so the sleeper sleeps on until nine. Three verbs --
snagged, dragged, slept -- carry the whole story.
"""

import os

ENTRY = "My 6 a.m. robot vacuum snagged my charger, dragged my still-ringing phone under the sofa, and I slept until nine."


def _write(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120 and "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        _write("/output/entry.txt", ENTRY)
    except OSError:
        _write("entry.txt", ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
