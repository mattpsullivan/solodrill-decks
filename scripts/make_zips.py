#!/usr/bin/env python3
"""Build docs/<deck>.zip for every folder in decks/.

Each deck's `solodrill.toml` holds the course id `solodrill import` installs.
That id must not change once people have imported the deck: card ids, and the
review history kept against them, include it.

Zips are reproducible: sorted entries, fixed timestamps, fixed permissions.
"""
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXED_TIME = (2020, 1, 1, 0, 0, 0)


def build(deck: Path, out: Path) -> int:
    files = sorted(p for p in deck.iterdir() if p.is_file())
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for path in files:
            info = zipfile.ZipInfo(path.name, FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, path.read_bytes())
    return len(files)


def main() -> int:
    decks = sorted(p for p in (ROOT / "decks").iterdir() if p.is_dir())
    for deck in decks:
        for required in ("LICENSE", "solodrill.toml"):
            if not (deck / required).is_file():
                print(f"{deck.name}: no {required} file; not built", file=sys.stderr)
                return 1
        out = ROOT / "docs" / f"{deck.name}.zip"
        count = build(deck, out)
        print(f"{out.relative_to(ROOT)}: {count} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
