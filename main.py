import os

ENTRY = (
    "3:07 a.m., laundry-chair ambush: your ankle slipped out of "
    "the blanket, so I signed it twice."
)


MAX_CHARS = 100


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
