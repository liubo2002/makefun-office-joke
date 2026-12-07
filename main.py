"""Entry for make.fun: The One-Sentence Office Joke-Off.

Writes the one-sentence office joke to /output/entry.txt.
"""

ENTRY = (
    "The printer has been 'warming up' since Tuesday, so I've started "
    "leaving it offerings of toner and a note that says 'take your time, king.'"
)


def main() -> None:
    # Self-check against the competition gate: 1-199 UTF-8 characters,
    # and the brief's one-sentence rule (single terminal period).
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, gate allows 1-199"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # One sentence: a single period, terminal (a closing quote may follow it).
    assert ENTRY.count(".") == 1 and ENTRY.rstrip("'\"").endswith("."), "entry must be one sentence"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
