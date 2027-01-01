# File Organiser

A lightweight Python command-line tool that sorts files by extension into Images, Documents, Videos, Audio, Archives and Other folders.

## Usage
Requires Python 3.8+; no external dependencies.

```bash
python file_organiser.py /path/to/folder
python file_organiser.py /path/to/folder --apply
```

The first command previews changes; the second moves files. Duplicate names receive numbered suffixes. Hidden files, symbolic links and subdirectories are skipped. Invalid paths are rejected. Use a backup and preview before applying: moves are not transactional and there is no undo feature. Do not run concurrent organisers on the same folder.

## Concepts
Path handling, dictionaries, loops, functions, argument parsing and exception handling.
