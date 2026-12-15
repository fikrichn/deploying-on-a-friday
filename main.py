"""Real pain, in one line: deploying on a Friday.

The joke treats a Friday deploy as a calendar invitation for weekend
panic, sent at exactly the moment everyone who could help logs off.
"""

ENTRY = (
    "Deploying on Friday is just scheduling your panic for the weekend, "
    "with better lighting and no one left to blame."
)
MAX_CHARS = 140


def main() -> None:
    """Print the entry and save it where the bounty runner expects it."""
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, over {MAX_CHARS}"
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        # Local runs may not have an /output directory; printing is enough.
        pass


if __name__ == "__main__":
    main()
