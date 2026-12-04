"""Entry for make.fun: The One-Sentence Office Joke-Off.

Writes the one-sentence office joke to /output/entry.txt.
"""

ENTRY = (
    "Our open-plan office is built for collaboration, which is why I do my "
    "real work in a locked bathroom stall with my laptop balanced on the "
    "toilet paper dispenser."
)


def main() -> None:
    # Self-check against the competition gate: 1-199 UTF-8 characters,
    # and the brief's one-sentence rule (single terminal period).
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, gate allows 1-199"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
