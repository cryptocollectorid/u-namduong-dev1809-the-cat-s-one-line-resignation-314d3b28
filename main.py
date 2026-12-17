"""Write the cat resignation entry."""
import os
from pathlib import Path

ENTRY = (
    "Effective immediately, I resign: the bowl was half-empty, the lap was "
    "occupied, and management keeps calling me 'pspsps'."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
