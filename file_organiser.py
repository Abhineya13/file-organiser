"""Organise files in a folder by extension, with preview by default."""
import argparse
from pathlib import Path
import shutil

CATEGORIES = {
    'Images': {'.jpg', '.jpeg', '.png', '.gif', '.webp'},
    'Documents': {'.pdf', '.docx', '.txt', '.xlsx', '.csv', '.pptx'},
    'Videos': {'.mp4', '.mov', '.avi'},
    'Audio': {'.mp3', '.wav', '.flac'},
    'Archives': {'.zip', '.tar', '.gz', '.7z'},
}


def category(path):
    return next((name for name, extensions in CATEGORIES.items()
                 if path.suffix.lower() in extensions), 'Other')


def organise(folder, apply=False):
    folder = Path(folder).resolve()
    if not folder.is_dir():
        raise ValueError('Choose an existing directory.')
    reserved = set()
    moves = []
    for source in sorted(folder.iterdir()):
        if source.is_symlink() or not source.is_file() or source.name.startswith('.'):
            continue
        if source.resolve() == Path(__file__).resolve():
            continue
        target_dir = folder / category(source)
        if target_dir.is_symlink() or (target_dir.exists() and not target_dir.is_dir()):
            raise ValueError(f'Unsafe destination: {target_dir}')
        target = target_dir / source.name
        number = 1
        while target.exists() or target.is_symlink() or target in reserved:
            target = target_dir / f'{source.stem}_{number}{source.suffix}'
            number += 1
        reserved.add(target)
        moves.append((source, target))
    for source, target in moves:
        print(f'{source.name} -> {target.relative_to(folder)}')
        if apply:
            target.parent.mkdir(exist_ok=True)
            if target.exists() or target.is_symlink():
                raise FileExistsError(target)
            shutil.move(str(source), str(target))
    return moves


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--apply', action='store_true', help='Actually move files')
    args = parser.parse_args()
    try:
        moves = organise(args.folder, args.apply)
    except (OSError, ValueError) as error:
        parser.exit(1, f'Error: {error}\n')
    print(f'{len(moves)} files {"moved" if args.apply else "planned (preview only)"}.')


if __name__ == '__main__':
    main()
