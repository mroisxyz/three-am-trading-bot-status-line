import os

ENTRY = ("3:23 AM: Position -$412. I have recalculated this 60 times "
         "hoping it would be a different number. It is not.")


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, the gate takes 1 to 140")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
