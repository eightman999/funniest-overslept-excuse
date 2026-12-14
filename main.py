import os

TEXT = "I overslept because my dream had a sequel and the credits kept rolling."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
