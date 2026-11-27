# File Automator

A Python command line tool that sorts the files in a folder into category folders, sets duplicates aside and writes a JSON report.

Built by **Oscar J. Villa García**.

## Warning

**This tool moves your files.** It has no undo option. Always run it with `--dry-run` first and review the output before running it for real.

Hidden and system files are moved too. On Windows this includes desktop.ini, which controls how a folder is displayed, so a folder such as Downloads can lose its custom name or icon. Review the dry run output for files like these before running it for real.

## Quick Start

```bash
git clone https://github.com/OscarJ290/file-automator.git
cd file-automator

# Preview without moving anything
python src/automator.py "path/to/folder" --dry-run

# Move the files
python src/automator.py "path/to/folder"
```

## What It Does

The tool processes the files at the first level of the folder you pass in. It does not look inside subfolders. Each file goes into a category folder based on its extension, ignoring letter case:

| Folder | Extensions |
| --- | --- |
| `Images` | `.jpg` `.jpeg` `.png` `.gif` `.webp` |
| `Documents` | `.pdf` `.doc` `.docx` `.xls` `.xlsx` `.ppt` `.pptx` `.txt` `.csv` |
| `Videos` | `.mp4` `.mov` `.avi` `.mkv` |
| `Audio` | `.mp3` `.wav` `.flac` `.aac` |
| `Code` | `.py` `.js` `.ts` `.cs` `.java` `.html` `.css` `.json` `.xml` |
| `Archives` | `.zip` `.rar` `.7z` `.tar` `.gz` |
| `Others` | Any other file, including files without an extension |

These rules are fixed in the code. There is no configuration file or option to change them.

Files keep their names. If a name already exists in the destination folder, the tool adds `_1`, `_2` and so on before the extension, so the existing file is not overwritten.

## Duplicates

Files are compared by their MD5 hash. When two or more files in the same run have identical content, the first one processed is sorted as usual and the rest are moved to `_Duplicates`. Files already inside subfolders are not part of the comparison. Nothing is deleted.

## Dry Run and Reports

With `--dry-run`, no files are moved and no category folders are created. A JSON report is still written.

Every run, with or without `--dry-run`, saves a report named `report_YYYYMMDD_HHMMSS.json` in the `output/` folder of this project. The report lists the source folder, the count for each category, each sorted file with its category, any duplicates found and a timestamp. It does not record the new name of a file that received a number.

In a dry run, the final message shows how many files would be organized, even though none were moved. Duplicates are counted separately from that total.

## Requirements

Python 3.11 or later. Only the standard library is used.

## License

MIT. See [LICENSE](LICENSE).
