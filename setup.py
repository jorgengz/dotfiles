#!/usr/bin/env python3

"""
Sets up normal dotfiles (i.e. on the form ~/.{name}) that are marked by an
appended underscore.

E.g. zshrc_ will be symlinked from ~/.zshrc
"""
import datetime
import shutil
from pathlib import Path

DOTFILES = Path(__file__).resolve().parent
BACKUP = DOTFILES / "backup"
HOME = Path.home()


def link(src: Path, dst: Path, timestamp: str) -> None:
    if dst.is_symlink() and dst.resolve() == src:
        print(f"Already linked '{dst}'")
        return

    if dst.is_symlink() or dst.exists():
        BACKUP.mkdir(exist_ok=True)
        backup = BACKUP / f"old{dst.name}-{timestamp}"
        shutil.move(str(dst), str(backup))
        print(f"Moved existing '{dst}' to '{backup}'")

    dst.symlink_to(src)
    print(f"Linked '{dst}' -> '{src}'")


def main() -> None:
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
    for src in sorted(DOTFILES.iterdir()):
        if src.is_file() and src.name.endswith("_"):
            link(src, HOME / f".{src.name[:-1]}", timestamp)


if __name__ == "__main__":
    main()

