import os

ENTRY = "we still haven't talked since dad's funeral but I set your plate out at Christmas again this year, just in case you showed up"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
