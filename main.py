import os

ENTRY = (
    "I stopped between 4 and 5 because the man from 4B tells his boss "
    "'you're breaking up, I'm in the elevator' every day, and today "
    "I made an honest man of him."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
