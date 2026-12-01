#!/usr/bin/env python3

"""
Sets up normal dotfiles (i.e. on the form ~/.{name}) that are marked by an
appended underscore.

E.g. zshrc_ will be symlinked from ~/.zshrc
"""
import os
import datetime
import shutil
import sys
import subprocess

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

    # Neovim reads its config from XDG_CONFIG_HOME if set
    config_home = Path(os.environ.get("XDG_CONFIG_HOME") or HOME / ".config")
    nvim_init = config_home / "nvim" / "init.vim"

    if not nvim_init.exists():
        nvim_init.parent.mkdir(parents=True, exist_ok=True)
        nvim_init.write_text("source ~/.vimrc\n")

    if sys.platform == "darwin":
        subprocess.run(
            ["git", "config", "--file", str(HOME / ".gitconfig.local"),
             "credential.helper", "osxkeychain"],
            check=True,
        )


if __name__ == "__main__":
    main()

