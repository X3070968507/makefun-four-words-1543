import os

# One line of direct speech, under the 140-character cap: the moment
# someone realises the room heard the thing meant for one person.
ENTRY = (
    '"Wait, is this mic live? Then forget everything I just said '
    'about the budget."'
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
