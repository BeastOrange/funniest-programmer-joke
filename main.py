"""One-liner programmer joke entry for the make.fun bounty.

Writes a single programmer joke to /output/entry.txt, with the punchline in the final words.
"""

import os

JOKE = "Programmers prefer dark mode because light attracts bugs."


def main():
    assert 1 <= len(JOKE) <= 140 and not JOKE.isspace(), (
        f"Joke must be 1 to 140 characters and not only whitespace (got {len(JOKE)} chars)."
    )
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_file = os.path.join(output_dir, "entry.txt")
    with open(entry_file, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
