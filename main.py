"""Emit the contest submission for the 'Your Session Has Expired' bounty.

Single source of truth for the entry text: the program writes it to
/output/entry.txt and prints a confirmation. No network calls, no
side effects beyond that one file.
"""

from pathlib import Path

# Contest limit: the entry must be a single line of at most 199 characters.
ENTRY = "Your session has expired. The 'Remember me' box you ticked was only remembering the good times. Please log in again \u2014 your password has also forgotten you."

OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the entry to disk and report success."""
    destination = Path(OUTPUT_PATH)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote entry to {destination}")


if __name__ == "__main__":
    main()
