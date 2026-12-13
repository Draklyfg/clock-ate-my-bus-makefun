import os
from pathlib import Path

ENTRY = "I was detained by a toddler who hid my shoes in her toy oven and demanded six cookies for their release."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
