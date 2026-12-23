import os
from pathlib import Path

ENTRY = (
    "I stopped between 6 and 7 at 8:58 because Dale rides one floor "
    "with open soup; let his 9:00 meeting smell him first."
)


def main() -> None:
    # The grader sets MAKEFUN_OUTPUT_DIR; /output is the documented default.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
