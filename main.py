"""Leave one courteous note after a catastrophic production deletion."""

import json
import os
from pathlib import Path

APOLOGY_DRAFT = (
    "With deepest apologies, I deleted production; please accept my "
    "delete key, my weekend, and a handwritten note to every row "
    "until each one is safely home again."
)
ENTRY_TITLE = "A Handwritten Note to Every Row"


def destination_folders():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    primary = Path(configured) if configured else Path("/output")
    return primary, primary / "output"


def place_files(note_text):
    for folder in destination_folders():
        folder.mkdir(parents=True, exist_ok=True)
        entry_path = folder / "entry.txt"
        entry_path.write_text(note_text + "\n", encoding="utf-8")
        entry_path.chmod(0o644)
        dossier = {"title": ENTRY_TITLE, "characters": len(note_text)}
        dossier_path = folder / "dossier.json"
        dossier_path.write_text(json.dumps(dossier) + "\n", encoding="utf-8")
        dossier_path.chmod(0o644)


def main():
    place_files(APOLOGY_DRAFT)
    print("DONE")


if __name__ == "__main__":
    main()
