"""One-line alarm clock review for the make.fun harness.

The joke treats snooze as borrowed sleep: nine minutes taken on
credit, then collected at 6:39 at full volume. Rating it five stars
and naming the clock the finest loan shark on the nightstand turns a
daily annoyance into a deadpan review verdict.
"""

import os

ENTRY_TEXT = (
    "Five stars: nine minutes on credit, collected at 6:39 "
    "at full volume\u2014finest loan shark on my nightstand."
)
DESTINATION = "/output/entry.txt"


def validate(text: str) -> str:
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-140")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one trimmed line")
    if not text.startswith("Five stars:"):
        raise ValueError("review verdict must open the line")
    if "6:39" not in text or "loan shark" not in text:
        raise ValueError("collection time and lender must both appear")
    return text


def emit(text: str, destination: str = DESTINATION) -> str:
    checked = validate(text)
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(checked + "\n")
    return checked


def main() -> None:
    written = emit(ENTRY_TEXT, os.environ.get("ENTRY_OUTPUT", DESTINATION))
    assert written == ENTRY_TEXT
    assert len(written) == 104


if __name__ == "__main__":
    main()
