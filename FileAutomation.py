import os
import shutil

# Define file type categories
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
    "Videos": [".mp4", ".avi", ".mov", ".mkv", ".flv"],
    "Documents": [".txt", ".pdf", ".docx", ".xlsx", ".pptx"],
    "Audio": [".mp3", ".wav", ".aac"],
}

def organize_files(source_folder, destination_folder):
    """
    Organizes all files in the source folder into subfolders by file type.
    """
    if not os.path.exists(source_folder):
        print(f"❌ Source folder does not exist: {source_folder}")
        return

    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)
        print(f"✅ Created destination folder: {destination_folder}")

    files_moved = 0

    for filename in os.listdir(source_folder):
        src_path = os.path.join(source_folder, filename)

        if os.path.isfile(src_path):
            moved = False
            ext = os.path.splitext(filename)[1].lower()

            # Check categories
            for category, extensions in FILE_CATEGORIES.items():
                if ext in extensions:
                    category_folder = os.path.join(destination_folder, category)
                    if not os.path.exists(category_folder):
                        os.makedirs(category_folder)
                    shutil.move(src_path, os.path.join(category_folder, filename))
                    print(f"Moved {filename} → {category}/")
                    files_moved += 1
                    moved = True
                    break

            # Move uncategorized files to 'Others'
            if not moved:
                others_folder = os.path.join(destination_folder, "Others")
                if not os.path.exists(others_folder):
                    os.makedirs(others_folder)
                shutil.move(src_path, os.path.join(others_folder, filename))
                print(f"Moved {filename} → Others/")
                files_moved += 1

    if files_moved == 0:
        print("⚠️ No files found to move.")
    else:
        print(f"\n🎉 Total files moved: {files_moved}")

if __name__ == "__main__":
    print("=== Universal File Organizer ===")
    source = input("Enter the full path of the source folder: ").strip()
    destination = input("Enter the full path of the destination folder: ").strip()
    organize_files(source, destination)