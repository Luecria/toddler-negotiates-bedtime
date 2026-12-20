# Entry polished after a first run.
"""Write the one-line entry to entry.txt and print it."""

import os

ENTRY = "Okay, I'll go to sleep after one more story—but make it the one about the toddler who never sleeps."

assert len(ENTRY) <= 120


def main():
    text = ENTRY + "\n"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
            output_file.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as output_file:
            output_file.write(text)
    print(ENTRY)


if __name__ == "__main__":
    main()
