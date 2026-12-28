"""Estimate logical file sizes from local ZIP directories without extracting files."""
import argparse
from pathlib import Path
from zipfile import ZipFile


def measure(path):
    with ZipFile(path) as archive:
        entries = [entry for entry in archive.infolist() if not entry.is_dir()]
    return path.stat().st_size, sum(entry.file_size for entry in entries)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archives", nargs="+", type=Path)
    args = parser.parse_args()
    packed = unpacked = 0
    for path in args.archives:
        size, expanded = measure(path)
        print(f"{path.name}  ZIP {size:,}  extracted {expanded:,} bytes")
        packed += size
        unpacked += expanded
    print(f"ZIPs {packed:,}  extracted {unpacked:,}  both {packed + unpacked:,} bytes")


if __name__ == "__main__":
    main()
