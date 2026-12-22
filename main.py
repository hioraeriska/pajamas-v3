import os
from pathlib import Path

LINE = "My wife sold my pants at our yard sale for $4; by noon the buyer, Dale, was grilling at my barbecue in them, and she charges me $10 to ask for them back."


def main() -> None:
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise ValueError("entry must be one line of 1-200 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
