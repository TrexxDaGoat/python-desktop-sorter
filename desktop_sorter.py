import os
import shutil
import logging
import argparse

"""
Desktop Sorter

Organizes files on the desktop into folders by file type.

Usage:
python desktop_sorter.py            # dry-run
python desktop_sorter.py --apply    # actually move files
"""

DESKTOP_PATH = os.path.join(os.environ.get("OneDrive", os.path.expanduser("~")), "Desktop")

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

FOLDERS = {
    "Images": [".png", ".jpg", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mov"],
    "Archives": [".zip", ".rar"],
}

def parse_args():
    parser = argparse.ArgumentParser(description="Sort Desktop files into folders (dry-run by default).")
    parser.add_argument("--apply", action="store_true", help="Actually move files. If omitted, dry-run.")
    return parser.parse_args()

def create_folders():
    for folder in FOLDERS:
        path = os.path.join(DESKTOP_PATH, folder)
        os.makedirs(path, exist_ok=True)

def move_files(apply):
    for file in os.listdir(DESKTOP_PATH):
        file_path = os.path.join(DESKTOP_PATH, file)

        if os.path.isfile(file_path):
            for folder, extensions in FOLDERS.items():
                if any(file.lower().endswith(ext) for ext in extensions):
                    destination = os.path.join(DESKTOP_PATH, folder, file)
                    if apply:
                        try:
                            shutil.move(file_path, destination)
                            logging.info(f"Moved {file} -> {folder}")
                        except Exception as e:
                            logging.error(f"Failed to move {file}: {e}")
                    else:
                        logging.info(f"DRY RUN: would move {file} -> {folder}")
                    break

def main():
    args = parse_args()
    apply = args.apply
    create_folders()
    move_files(apply)

if __name__ == "__main__":
    main()