"""Write the printer's excuse as the sole judged artifact."""

import os
from pathlib import Path


EXCUSE = (
    "I jammed your 5:40 boarding pass again because you keep yanking Tray 2; "
    "enjoy showing the gate agent a ticket that says \"PAPER JAM.\""
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
