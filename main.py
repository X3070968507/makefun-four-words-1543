import os

# One line of direct speech, under the 140-character cap: the moment
# someone realises the whole room heard what was meant for one person,
# and the regret lands before the sentence even finishes. Kept uneven
# on purpose, the way it would actually come out of a mouth.
# The budget detail gives the panic a concrete reason to exist.
# Asking everyone to forget it only makes the room remember harder.
# Nothing here needs names, places, or any setup before the quote.
# Read aloud, the second half should tumble out faster than the first.
ENTRY = (
    '"Wait, is this mic live? Oh no — forget the budget bit, forget all of it."'
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
