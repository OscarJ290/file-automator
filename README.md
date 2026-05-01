# ⚙️ File Automator — Portfolio Project

A Python CLI tool that automatically organizes, renames, and cleans files in any directory. Supports dry-run previews, duplicate detection, and JSON reports.

Built by **Oscar J. Villa García** · [ojviga@gmail.com](mailto:ojviga@gmail.com)

---

## 🚀 Quick Start

```bash
git clone https://github.com/oscarjvilla290/file-automator.git
cd file-automator

# Preview without moving anything
python src/automator.py "C:/Users/You/Downloads" --dry-run

# Organize + clean empty folders
python src/automator.py "C:/Users/You/Downloads" --clean-empty
```

---

## ✨ Features

- 📁 Sorts files into folders by type (Images, Documents, Videos, Code, Archives...)
- 🔍 Detects and isolates **duplicate files** via MD5 hashing
- 👁️ **Dry-run mode** — preview changes before applying
- 📊 Saves a JSON report after every run

---

## 🛠️ Tech Stack

**Python 3.11+** — stdlib only (no external dependencies)

---

## 📄 License

MIT
