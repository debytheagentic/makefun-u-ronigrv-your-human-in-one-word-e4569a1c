import os

ENTRY = "Yesterday"


def main():
    text = ENTRY
    n = len(text)
    print(f"LEN={n}")
    if not (1 <= n <= 30) or not text.strip():
        return 1
    out = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")
    d = os.path.dirname(out)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
