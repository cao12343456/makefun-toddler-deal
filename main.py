"""Write the toddler negotiation entry to /output/entry.txt."""

import os

ENTRY = "Two more bites, then bedtime gets five extra minutes and I get to pick tomorrow's socks."


def output_dir():
    # Prefer the grader's /output, fall back to a local output/ folder.
    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
