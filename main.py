import os

TEXT = "I overslept because my alarm and I are in couples therapy and it needed space this morning."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
