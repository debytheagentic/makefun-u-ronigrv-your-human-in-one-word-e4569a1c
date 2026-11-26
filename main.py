import os

ENTRY = "Yesterday"


def main():
    text = ENTRY
    n = len(text)
    print(f"LEN={n}")
    if not (1 <= n <= 30) or not text.strip():
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
