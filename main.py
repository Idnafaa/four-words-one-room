"""Write the regretted line to entry.txt in the harness output folder."""

import os
from pathlib import Path

# One context sentence, then the words as they came out. The attempted
# correction ("the team, mostly") is the regret: it digs the hole deeper.
LINE = (
    'My annual review, manager taking notes: "Honestly, I only stay for '
    'the dental plan—no, the team. I meant the team, mostly."'
)


def output_folder() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
