import os

LINE = (
    "Grandma's chicken adobo, dark and glossy over steaming rice: the trick "
    "is a spoon of brown sugar and never stirring once the vinegar goes in, "
    "enforced with a wooden spoon and zero appeals."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
