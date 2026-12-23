#!/usr/bin/env python3
"""Write the one-line image prompt entry and verify it on readback."""

from pathlib import Path

ENTRY = (
    "[SUBJECT] at eye level, close enough to see texture, soft window light, "
    "plain backdrop. Forced detail: one loose red thread tied around it."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1 to 140 characters, got {len(text)}")
    text.encode("utf-8")


def write_best_effort(path: Path, text: str) -> bool:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return True
    except OSError:
        return False


def main() -> None:
    validate(ENTRY)

    local_path = Path("output/entry.txt")
    if not write_best_effort(local_path, ENTRY):
        raise OSError(f"could not write {local_path}")
    write_best_effort(Path("/output/entry.txt"), ENTRY)

    readback = local_path.read_text(encoding="utf-8")
    validate(readback)
    if readback != ENTRY:
        raise ValueError("readback does not match entry")

    print(readback)
    print(f"{len(readback)} characters")


if __name__ == "__main__":
    main()
