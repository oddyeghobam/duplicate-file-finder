import hashlib
import argparse
from pathlib import Path
from collections import defaultdict


def file_hash(path):
    sha256 = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def find_duplicates(folder):
    files_by_size = defaultdict(list)
    groups = defaultdict(list)

    for path in folder.rglob("*"):
        try:
            if not path.is_symlink() and path.is_file():
                size = path.stat().st_size
                if size > 0:
                    files_by_size[size].append(path)
        except OSError as error:
            print(f"Skipped {path}: {error}")

    for size, paths in files_by_size.items():
        if len(paths) < 2:
            continue

        for path in paths:
            try:
                groups[(size, file_hash(path))].append(path)
            except OSError as error:
                print(f"Skipped {path}: {error}")

    return {
        key: paths for key, paths in groups.items()
        if len(paths) > 1
    }


def main():
    parser = argparse.ArgumentParser(
        description="Find duplicate files safely."
    )

    parser.add_argument("folder", type=Path)
    args = parser.parse_args()

    if not args.folder.is_dir():
        parser.error("Please select a valid folder.")

    duplicates = find_duplicates(args.folder)
    total_wasted = 0

    for index, ((size, digest), paths) in enumerate(
        duplicates.items(), start=1
    ):
        print(f"\nDuplicate group {index}:")

        for path in paths:
            print(f"  {path}")

        total_wasted += size * (len(paths) - 1)

    if not duplicates:
        print("No duplicate files found.")

    print(f"\nDuplicate groups: {len(duplicates)}")
    print(f"Potential savings: {total_wasted / 1024**2:.2f} MiB")


if __name__ == "__main__":
    main()
