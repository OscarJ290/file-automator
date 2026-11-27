"""
File Automator - Portfolio Project
Author: Oscar J. Villa García
Description: Sorts the files at the first level of a folder into category folders by extension, moves duplicates to _Duplicates and writes a JSON report. Rules are fixed in the code.
"""

import os, shutil, logging, hashlib, json, argparse
from pathlib import Path
from datetime import datetime
from collections import defaultdict

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)

OUTPUT_DIR = Path(__file__).parent.parent / "output"

RULES = {
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images", ".gif": "Images", ".webp": "Images",
    ".pdf": "Documents", ".doc": "Documents", ".docx": "Documents", ".xls": "Documents",
    ".xlsx": "Documents", ".ppt": "Documents", ".pptx": "Documents", ".txt": "Documents", ".csv": "Documents",
    ".mp4": "Videos", ".mov": "Videos", ".avi": "Videos", ".mkv": "Videos",
    ".mp3": "Audio", ".wav": "Audio", ".flac": "Audio", ".aac": "Audio",
    ".py": "Code", ".js": "Code", ".ts": "Code", ".cs": "Code", ".java": "Code",
    ".html": "Code", ".css": "Code", ".json": "Code", ".xml": "Code",
    ".zip": "Archives", ".rar": "Archives", ".7z": "Archives", ".tar": "Archives", ".gz": "Archives",
}

def file_hash(path, chunk=8192):
    h = hashlib.md5()
    with open(path, "rb") as f:
        while data := f.read(chunk):
            h.update(data)
    return h.hexdigest()

def safe_name(dest_dir, filename):
    dest = dest_dir / filename
    if not dest.exists():
        return dest
    stem, suffix = Path(filename).stem, Path(filename).suffix
    counter = 1
    while dest.exists():
        dest = dest_dir / f"{stem}_{counter}{suffix}"
        counter += 1
    return dest

def organize(source_dir, dry_run=False):
    source = Path(source_dir).resolve()
    if not source.exists():
        raise FileNotFoundError(f"Directory not found: {source}")
    stats, moved_files, duplicates, seen_hashes = defaultdict(int), [], [], {}
    log.info(f"{'[DRY RUN] ' if dry_run else ''}Organizing: {source}")
    for file in source.iterdir():
        if not file.is_file():
            continue
        ext = file.suffix.lower()
        folder = RULES.get(ext, "Others")
        dest_dir = source / folder
        h = file_hash(file)
        if h in seen_hashes:
            log.warning(f"Duplicate: {file.name}")
            duplicates.append({"file": str(file), "duplicate_of": str(seen_hashes[h])})
            stats["duplicates"] += 1
            if not dry_run:
                dup_dir = source / "_Duplicates"
                dup_dir.mkdir(exist_ok=True)
                shutil.move(str(file), safe_name(dup_dir, file.name))
            continue
        seen_hashes[h] = file
        if not dry_run:
            dest_dir.mkdir(exist_ok=True)
        dest_path = safe_name(dest_dir, file.name)
        log.info(f"  {file.name:40s} -> {folder}/")
        if not dry_run:
            shutil.move(str(file), dest_path)
        moved_files.append({"file": file.name, "category": folder})
        stats[folder] += 1
        stats["total"] += 1
    return {"source": str(source), "dry_run": dry_run, "moved": dict(stats), "files": moved_files, "duplicates": duplicates, "timestamp": datetime.now().isoformat()}

def save_report(report, output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = output_dir / f"report_{ts}.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    log.info(f"Report saved -> {path}")
    return path

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="File Automator")
    parser.add_argument("source", help="Directory to organize")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    report = organize(args.source, dry_run=args.dry_run)
    out_dir = Path(__file__).parent.parent / "output"
    save_report(report, out_dir)
    print(f"\nDone. {report['moved'].get('total', 0)} files organized.")
