# Duplicate File Finder

A lightweight Python command-line tool that finds identical files and estimates
how much storage duplicate copies occupy, without modifying any files.

## Requirements

- Python 3.10 or newer
- No third-party dependencies

## Getting started

Clone or download this repository, then open a terminal in the project folder.

Windows:

```powershell
python duplicate_finder.py "C:\Users\YourName\Downloads"
```

macOS or Linux:

```bash
python3 duplicate_finder.py ~/Downloads
```

Replace the folder with the directory you want to inspect.

## How it works

1. Scan a directory and its subdirectories.
2. Group non-empty regular files by size.
3. Compute SHA-256 hashes for files with matching sizes.
4. Report matching size-and-hash groups and estimated storage savings.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Limitations

The tool reports duplicates but does not delete or move them. It skips empty
files and file symlinks. Estimated savings are based on logical file sizes, not
actual disk allocation; hard links, deduplicated storage and compression may
reduce the achievable savings. Files that change while being scanned may make
results inaccurate. Review results before taking any action.

## Possible improvements

- CSV report export
- An optional graphical interface
- Hard-link detection
- Interactive review of duplicate groups
