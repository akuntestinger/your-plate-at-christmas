"""Write the single unsent-text sentence for this bounty to entry.txt.

The program has exactly one job: place ENTRY, unchanged and followed by
a single newline, into entry.txt inside the output directory named by
the MAKEFUN_OUTPUT_DIR environment variable (default: /output).
"""

import os


ENTRY = "we still haven't talked since dad's funeral but I set your plate out at Christmas again this year, just in case you showed up"


def output_path():
    """Return the path of entry.txt inside the configured output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def main():
    """Create the output directory if needed and write the entry file."""
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
