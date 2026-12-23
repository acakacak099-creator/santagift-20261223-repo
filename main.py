import os

ENTRY = (
    "Ho ho — sorry, kiddo: your name sits right above your brother's on "
    "my list, and one sneeze from Blitzen slid my finger down a line. "
    "That coal was his."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
