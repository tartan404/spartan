from pathlib import Path
from datetime import datetime
import shutil
import os
import time

banner = r"""
 ███████╗██████╗  █████╗ ██████╗ ████████╗ █████╗ ███╗   ██╗
 ██╔════╝██╔══██╗██╔══██╗██╔══██╗╚══██╔══╝██╔══██╗████╗  ██║
 ███████╗██████╔╝███████║██████╔╝   ██║   ███████║██╔██╗ ██║
 ╚════██║██╔═══╝ ██╔══██║██╔══██╗   ██║   ██╔══██║██║╚██╗██║
 ███████║██║     ██║  ██║██║  ██║   ██║   ██║  ██║██║ ╚████║
 ╚══════╝╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝

  ██████╗ ██████╗  ██████╗  █████╗ ███╗   ██╗██╗███████╗███████╗██████╗
 ██╔═══██╗██╔══██╗██╔════╝ ██╔══██╗████╗  ██║██║╚══███╔╝██╔════╝██╔══██╗
 ██║   ██║██████╔╝██║  ███╗███████║██╔██╗ ██║██║  ███╔╝ █████╗  ██████╔╝
 ██║   ██║██╔══██╗██║   ██║██╔══██║██║╚██╗██║██║ ███╔╝  ██╔══╝  ██╔══██╗
 ╚██████╔╝██║  ██║╚██████╔╝██║  ██║██║ ╚████║██║███████╗███████╗██║  ██║
  ╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝╚══════╝╚══════╝╚═╝  ╚═╝
"""

downloads = Path.home() / "Downloads"
organizer = downloads / "Spartan Organizer"

fileTypes = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".tiff", ".svg", ".ico"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".webm", ".wmv", ".flv"],
    "Music": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".xls", ".xlsx", ".ppt", ".pptx", ".csv"],
    "Compressed Files": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Applications": [".exe", ".msi", ".apk", ".appx"],
    "Code": [".py", ".js", ".html", ".css", ".json", ".xml", ".java", ".cpp", ".c", ".cs", ".lua", ".bat", ".cmd"],
    "Torrents": [".torrent"]
}

def clearScreen():
    os.system("cls" if os.name == "nt" else "clear")

def pause():
    input("\nPress ENTER to continue...")

def getCategory(file):
    extension = file.suffix.lower()

    for category, extensions in fileTypes.items():
        if extension in extensions:
            return category

    return "Other"

def safeName(path):
    if not path.exists():
        return path

    baseName = path.stem
    extension = path.suffix
    folder = path.parent
    number = 1

    while True:
        newPath = folder / f"{baseName} ({number}){extension}"

        if not newPath.exists():
            return newPath

        number += 1

def getDownloadFiles():
    if not downloads.exists():
        return []

    files = []

    for file in downloads.iterdir():
        if file.is_file():
            if file.name.lower() in ["spartan organizer.py", "open spartan organizer.bat"]:
                continue

            files.append(file)

    return files

def scanDownloads():
    clearScreen()
    print(banner)
    print("DOWNLOADS SCAN\n")

    files = getDownloadFiles()

    if not files:
        print("No loose files were found in Downloads.")
        pause()
        return

    counter = {}

    for file in files:
        category = getCategory(file)
        counter[category] = counter.get(category, 0) + 1

    print(f"Scanned folder: {downloads}\n")
    print(f"Files found: {len(files)}\n")

    for category in sorted(counter):
        print(f"{category}: {counter[category]}")

    pause()

def createReport(movedFiles):
    reports = organizer / "Reports"
    reports.mkdir(parents=True, exist_ok=True)

    date = datetime.now().strftime("%Y-%m-%d %H-%M-%S")
    report = reports / f"report {date}.txt"

    with open(report, "w", encoding="utf-8") as file:
        file.write("Spartan Organizer\n")
        file.write(f"Date: {date}\n")
        file.write(f"Moved files: {len(movedFiles)}\n\n")

        for old, new in movedFiles:
            file.write(f"{old} -> {new}\n")

    return report

def organizeDownloads():
    clearScreen()
    print(banner)
    print("ORGANIZE DOWNLOADS\n")

    files = getDownloadFiles()

    if not files:
        print("There are no loose files to organize.")
        pause()
        return

    print(f"{len(files)} files were found in Downloads.")
    answer = input("Do you want to organize them now? y/n: ").strip().lower()

    if answer != "y":
        print("\nOperation cancelled.")
        pause()
        return

    organizer.mkdir(exist_ok=True)
    movedFiles = []

    for file in files:
        category = getCategory(file)
        destinationFolder = organizer / category
        destinationFolder.mkdir(exist_ok=True)

        destination = safeName(destinationFolder / file.name)

        try:
            shutil.move(str(file), str(destination))
            movedFiles.append((file.name, str(destination)))
            print(f"Moved: {file.name}")
        except Exception as error:
            print(f"Could not move: {file.name} | {error}")

    report = createReport(movedFiles)

    print("\nOrganization completed.")
    print(f"Moved files: {len(movedFiles)}")
    print(f"Report created: {report}")

    pause()

def renameImages():
    clearScreen()
    print(banner)
    print("RENAME IMAGES\n")

    print("Type the folder path.")
    print("Leave it empty to use Downloads.\n")

    text = input("Path: ").strip().strip('"')
    folder = Path(text) if text else downloads

    if not folder.exists() or not folder.is_dir():
        print("\nThe folder does not exist.")
        pause()
        return

    imageExtensions = fileTypes["Images"]
    images = []

    for file in folder.iterdir():
        if file.is_file() and file.suffix.lower() in imageExtensions:
            images.append(file)

    images.sort(key=lambda item: item.name.lower())

    if not images:
        print("\nNo images were found in that folder.")
        pause()
        return

    print(f"\nImages found: {len(images)}")
    answer = input("Do you want to rename them as image001, image002, image003...? y/n: ").strip().lower()

    if answer != "y":
        print("\nOperation cancelled.")
        pause()
        return

    temporaryFiles = []

    for index, file in enumerate(images, start=1):
        temporary = folder / f"spartan temp {index}{file.suffix.lower()}"
        temporary = safeName(temporary)
        file.rename(temporary)
        temporaryFiles.append(temporary)

    renamedFiles = []

    for index, file in enumerate(temporaryFiles, start=1):
        newName = folder / f"image{index:03d}{file.suffix.lower()}"
        newName = safeName(newName)
        file.rename(newName)
        renamedFiles.append(newName.name)
        print(f"Renamed: {newName.name}")

    print("\nRename completed.")
    print(f"Renamed images: {len(renamedFiles)}")

    pause()

def openOrganizerFolder():
    organizer.mkdir(exist_ok=True)
    os.startfile(organizer)

def menu():
    while True:
        clearScreen()
        print(banner)
        print("1. Scan Downloads")
        print("2. Organize Downloads")
        print("3. Rename Images")
        print("4. Open Spartan Organizer Folder")
        print("5. Exit\n")

        option = input("Choose an option: ").strip()

        if option == "1":
            scanDownloads()
        elif option == "2":
            organizeDownloads()
        elif option == "3":
            renameImages()
        elif option == "4":
            openOrganizerFolder()
            time.sleep(1)
        elif option == "5":
            break
        else:
            print("\nInvalid option.")
            time.sleep(1)

menu()