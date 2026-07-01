import shutil
from pathlib import Path

from config import get_category
from logger import setup_logger
from utils import create_folder, get_unique_filename


class FileOrganizer:

    def __init__(self, source_directory: str, dry_run: bool = False):

        self.source_directory = Path(source_directory)
        self.dry_run = dry_run

        self.logger = setup_logger()

        self.total_files = 0
        self.files_moved = 0
        self.files_skipped = 0
        self.errors = 0

    def scan_directory(self):
        """
        Returns all files in the source directory recursively.
        """

        if not self.source_directory.exists():
            raise FileNotFoundError(
                f"Directory not found: {self.source_directory}"
            )

        files = []

        for item in self.source_directory.rglob("*"):

            if item.is_file():

                if item.parent.name in [
                    "Images",
                    "Documents",
                    "Python_Code",
                    "Web",
                    "Excel",
                    "Presentations",
                    "Videos",
                    "Music",
                    "Archives",
                    "Executables",
                    "Other"
                ]:
                    continue

                files.append(item)

        return files

    def organize_files(self):
      

        files = self.scan_directory()

        for file in files:

            self.total_files += 1

            category = get_category(file.suffix)

            destination_folder = self.source_directory / category

            create_folder(destination_folder)

            destination = destination_folder / file.name

            destination = get_unique_filename(destination)

            try:

                if self.dry_run:

                    print(f"[DRY RUN] {file.name} -> {category}")

                    self.logger.info(
                        f"DRY RUN : {file.name} -> {category}"
                    )

                    self.files_skipped += 1

                else:

                    shutil.move(str(file), str(destination))

                    print(f"Moved : {file.name} -> {category}")

                    self.logger.info(
                        f"Moved '{file.name}' -> '{category}'"
                    )

                    self.files_moved += 1

            except PermissionError:

                self.errors += 1

                self.logger.error(
                    f"Permission denied : {file}"
                )

            except Exception as error:

                self.errors += 1

                self.logger.error(
                    f"{file} -> {error}"
                )

    def print_summary(self):
       

        print("\n" + "=" * 45)
        print("        ORGANIZATION SUMMARY")
        print("=" * 45)

        print(f"Files Scanned : {self.total_files}")
        print(f"Files Moved   : {self.files_moved}")
        print(f"Files Skipped : {self.files_skipped}")
        print(f"Errors        : {self.errors}")

        print("=" * 45)