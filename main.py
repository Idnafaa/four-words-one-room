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


def check(line: str) -> str:
    """Hold the line to the gate: one line, 1-140 characters, quoted speech."""
    if "\n" in line or not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, gate wants 1-140")
    if line.count('"') != 2:
        raise ValueError("the spoken sentence must sit inside one pair of quotes")
    return line


def main() -> None:
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(check(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
