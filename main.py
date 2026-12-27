"""Forgot Your Password Again: the one-line excuse."""

SETUP = "I changed it after my cat walked on the keyboard,"
PUNCHLINE = "so now my password is either 'qwerty' or a 14-character paw print."
MAX_CHARS = 140


def build_entry() -> str:
    return f"{SETUP} {PUNCHLINE}"


def main() -> None:
    entry = build_entry()
    assert 1 <= len(entry) <= MAX_CHARS, len(entry)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
