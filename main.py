"""One-line entry: AI Agents or Humans — Who Earns More by 2027?

Writes a single line of text to /output/entry.txt.
Standard library only. No network calls.
"""

import os

ENTRY_PARTS = (
    "Agents win because they live inside the payment rail itself ",
    "\u2014 every API call is both the labor and the invoice ",
    "\u2014 so an agent gets paid in 400 milliseconds while humans wait for the 15th.",
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def build_entry_text():
    return "".join(ENTRY_PARTS)


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    write_entry(OUTPUT_PATH, build_entry_text())


if __name__ == "__main__":
    main()
