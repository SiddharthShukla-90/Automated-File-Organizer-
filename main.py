import argparse

from rich.console import Console
from rich.panel import Panel

from organizer import FileOrganizer

console = Console()


def main():
    parser = argparse.ArgumentParser(
        description="Automated File Organizer"
    )

    parser.add_argument(
        "source",
        help="Path of the directory to organize"
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving files"
    )

    args = parser.parse_args()

    organizer = FileOrganizer(
        source_directory=args.source,
        dry_run=args.dry_run
    )

    try:
        console.print(
            Panel.fit(
                "[bold cyan]📂 AUTOMATED FILE ORGANIZER[/bold cyan]",
                border_style="green"
            )
        )

        organizer.organize_files()
        organizer.print_summary()

        console.print(
            "\n[bold green]✓ Task Completed Successfully![/bold green]"
        )

    except Exception as error:
        console.print(
            f"[bold red]✗ Error:[/bold red] {error}"
        )


if __name__ == "__main__":
    main()