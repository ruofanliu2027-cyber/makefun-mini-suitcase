"""Emit the suitcase mini entry to the platform output folder."""

import os
from pathlib import Path

# The single sentence this entry exists to deliver.
SENTENCE = (
    "You sat on me to force the souvenirs in, dragged me across the airport floor, "
    "then left me unopened by the door for a week with your damp socks."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"
PERMISSIONS = 0o644


def prepare_folder(folder: Path) -> None:
    """Create the destination folder when it is not already present."""
    folder.mkdir(parents=True, exist_ok=True)


def save_sentence(target: Path, sentence: str) -> int:
    """Write sentence plus one newline; return characters written."""
    payload = sentence + "\n"
    target.write_text(payload, encoding="utf-8")
    os.chmod(target, PERMISSIONS)
    return len(sentence)


def run() -> None:
    # Folder first, then the file, then a short confirmation for the log.
    prepare_folder(OUTPUT_DIR)
    count = save_sentence(OUTPUT_FILE, SENTENCE)
    print(f"entry saved: {count} characters -> {OUTPUT_FILE}")


if __name__ == "__main__":
    run()
