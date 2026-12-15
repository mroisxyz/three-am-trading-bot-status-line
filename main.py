import os

ENTRY = ("3:02 AM: we were green for 11 seconds. Best moment of my life. "
         "Wanted you awake for it. It's gone now. Never mind. Still holding.")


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
