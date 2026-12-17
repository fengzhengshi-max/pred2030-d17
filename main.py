"""Write a one-line funny prediction about the world in 2030.

The bounty gate accepts UTF-8 text of 1 to 160 characters in
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

# Final pick: a specific, believable slice of 2030 home life with a warm
# twist at the end, rather than a generic gadget or meeting joke.
ENTRY = (
    "In 2030, Grandma's robot helper will cook, clean, and water her "
    "tomatoes, then lose at cards to her every Sunday on purpose."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
