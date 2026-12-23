import os

LINE = (
    "I hauled your wet swimsuit and three snow globes home, and I'm still "
    "unzipped by the door like this trip was my idea."
)


def main():
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 160, len(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
