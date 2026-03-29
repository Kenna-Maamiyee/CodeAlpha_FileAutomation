 # FileAutomation – Universal File Organizer 📂✨

**FileAutomation** is a Python script that helps you automatically organize files in a folder by their type. It sorts files into categories like Images, Videos, Documents, Audio, and moves uncategorized files into an "Others" folder. This is ideal for decluttering downloads, project folders, or any messy directory.

---

## Features

* ✅ Automatically detects file types and organizes them into folders.
* ✅ Supports multiple file categories:

  * Images: `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.tiff`
  * Videos: `.mp4`, `.avi`, `.mov`, `.mkv`, `.flv`
  * Documents: `.txt`, `.pdf`, `.docx`, `.xlsx`, `.pptx`
  * Audio: `.mp3`, `.wav`, `.aac`
* ✅ Moves uncategorized files into an `Others` folder.
* ✅ Creates destination folders automatically if they do not exist.
* ✅ Provides console feedback for each file moved.

---

## Requirements

* Python 3.x
* Standard Python libraries: `os`, `shutil` (no external dependencies)

---

## Installation

1. Clone or download this repository:

```bash
git clone https://github.com/yourusername/FileAutomation.git
```

2. Navigate to the folder:

```bash
cd FileAutomation
```

3. Make sure Python 3 is installed:

```bash
python --version
```

---

## Usage

1. Run the script:

```bash
python file_organizer.py
```

2. Enter the full path of the **source folder** when prompted:

```
Enter the full path of the source folder: C:\Users\YourName\Downloads
```

3. Enter the full path of the **destination folder** where organized files will be placed:

```
Enter the full path of the destination folder: C:\Users\YourName\Organized
```

4. The script will automatically move files into categorized subfolders:

```
Moved vacation.jpg → Images/
Moved project.docx → Documents/
Moved movie.mp4 → Videos/
Moved random.zip → Others/
```

5. At the end, a summary of total files moved will be displayed:

```
🎉 Total files moved: 10
```

---

## Folder Structure After Running

```
destination_folder/
│
├── Images/
│   ├── photo1.jpg
│   └── wallpaper.png
├── Videos/
│   ├── movie.mp4
│   └── clip.avi
├── Documents/
│   ├── report.pdf
│   └── notes.txt
├── Audio/
│   ├── song.mp3
│   └── recording.wav
└── Others/
    └── archive.zip
```

---

## Customization

* Add or remove file types in the `FILE_CATEGORIES` dictionary in `file_organizer.py`:

```python
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
    "Videos": [".mp4", ".avi", ".mov", ".mkv", ".flv"],
    "Documents": [".txt", ".pdf", ".docx", ".xlsx", ".pptx"],
    "Audio": [".mp3", ".wav", ".aac"],
}
```

* Add new categories or change folder names as needed.

---

## Notes

* ⚠️ Make sure files in the source folder are **not open** in any other application.
* ⚠️ Files with the same name in the destination folder **will be overwritten**.

---


## 👤 Author

Developed by **Yohannes Alemayehu**

---

## 📜 License

This project is open-source and free to use for learning purposes.
