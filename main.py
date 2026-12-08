"""Write the one-line explanation to entry.txt (deterministic, stdlib only)."""
import os
from pathlib import Path

LINE = (
    "I renamed every variable to data2 because 'data' was taken and "
    "consistent naming was requested; search now returns everything "
    "\u2014 complete observability."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
