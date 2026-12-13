import os
from pathlib import Path

ENTRY = "★★☆☆☆ 2:13 a.m. $47 'limited' snacks, a $9.99 app unopened since March, and $0.37 in round-ups he calls an emergency fund—I need a new owner."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    try:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
