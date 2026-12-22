"""Write the printer's excuse as the sole judged artifact."""

import os
from pathlib import Path


EXCUSE = (
    "I jammed your 5:40 boarding pass again because you keep kicking Tray 2; "
    "enjoy being told to remove your shoes by a bigger machine."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
