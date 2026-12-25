"""One-line excuse from a toaster that burned breakfast."""

import os

# Draft candidates considered before choosing:
# - setting cranked to 7 while owner argued with the kettle
# - crumb tray untouched since March, toast made to match
# - buttered-before-toasting panic
# - snooze button hit four times, both giving up early
# The crumb-tray version won: specific, petty, punchline lands last.
# Final polish added "frankly" for the toaster's wounded dignity.

ENTRY = (
    "I only burned it because you haven't emptied my crumb tray since "
    "March, and frankly I refuse to be the only one here with standards."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
