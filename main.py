"""One-Star Earth: an alien tourist's verdict, written to /output/entry.txt."""

import os

OPENING = (
    "The brochure promised free oxygen and sea views, but the oxygen "
    "thins the higher you climb, the sea charges admission, and my "
    "airport transfer spent two hours honking in a queue of metal boxes."
)
VERDICT = "One star: come for the view, leave before the bill."


def review_text() -> str:
    return OPENING + " " + VERDICT


def main() -> None:
    text = review_text()
    assert 1 <= len(text) <= 250, len(text)
    assert text.count(".") == 2, text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
