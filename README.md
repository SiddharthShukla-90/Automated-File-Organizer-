# 📂 Automated File Organizer

A Python-based command-line application that automatically organizes files into categorized folders based on their file extensions.

---

## 🚀 Features

- 📁 Automatic file categorization
- 🔍 Recursive directory scanning
- 📄 Organizes documents, images, videos, music, archives, code files, and more
- 📝 Logging support
- ⚠️ Duplicate filename handling
- 🛡️ Error handling
- 🖥️ Command-Line Interface (CLI)
- 👀 Dry Run mode for previewing changes

---

## 🛠️ Technologies Used

- Python 3
- pathlib
- shutil
- argparse
- logging

---

## 📂 Project Structure

```
Automated File Organizer
│
├── config.py
├── logger.py
├── organizer.py
├── utils.py
├── main.py
├── README.md
├── LICENSE
└── requirements.txt
```

---

## ▶️ Usage

```bash
python main.py "C:\Path\To\Folder"
```

Example:

```bash
python main.py "C:\Users\User\Downloads"
```

Dry Run:

```bash
python main.py "C:\Users\User\Downloads" --dry-run
```

---

## 📌 Features Implemented

- Directory Traversal
- File Type Detection
- Automatic Folder Creation
- Duplicate File Handling
- Logging
- Summary Report
- Error Handling
- Command-Line Arguments

---

## 👨‍💻 Author

**Siddharth Shukla**

Master of Computer Applications (MCA)
