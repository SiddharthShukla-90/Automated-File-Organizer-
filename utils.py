from pathlib import Path


def create_folder(folder_path: Path) -> None:

    folder_path.mkdir(parents=True, exist_ok=True)


def get_unique_filename(destination: Path) -> Path:


    if not destination.exists():
        return destination

    counter = 1

    while True:

        new_name = (
            f"{destination.stem}({counter})"
            f"{destination.suffix}"
        )

        new_path = destination.with_name(new_name)

        if not new_path.exists():
            return new_path

        counter += 1
if __name__ == "__main__":

    from pathlib import Path

    file = Path("Documents/report.pdf")

    unique = get_unique_filename(file)

    print(unique)