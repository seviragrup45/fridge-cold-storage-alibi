import os

ENTRY = (
    "2:12am. It said 'DO NOT EAT — MARK' in permanent marker. "
    "You ate it in my light, no plate. I'm cold storage, not your alibi."
)


def main():
    # Gate: one line, 1 to 139 characters, not only white space.
    assert 1 <= len(ENTRY) <= 139
    assert ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
