import os

# One line, no consequences: the screen-share moment every team dreads.
LINE = (
    "Boss, every time you screen-share 47 tabs and say 'let me just "
    "find it,' we play tab roulette, praying the 'how to fire someone "
    "nicely' tab isn't about us."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
