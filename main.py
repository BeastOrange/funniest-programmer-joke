import os

JOKE = "Programmers prefer dark mode because light attracts bugs."


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_file = os.path.join(output_dir, "entry.txt")
    with open(entry_file, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
