"""Renders the Slurm command reference card as a Rich Table."""
from rich.table import Table
from rich import box

from slurm_tutor.data.reference import REFERENCE_SECTIONS
from slurm_tutor.ui import console as _console_module
from slurm_tutor.ui import menus, panels


def run_reference_viewer() -> None:
    """Display the full command reference, section by section."""
    console = _console_module.console

    while True:
        panels.print_section_header("Slurm Command Reference")

        section_names = [s.title for s in REFERENCE_SECTIONS]
        section_names.append("Show ALL sections")
        section_names.append("← Back to Main Menu")

        choice = menus.select("Choose a section to view:", section_names)
        if choice is None or choice == "← Back to Main Menu":
            return

        if choice == "Show ALL sections":
            for section in REFERENCE_SECTIONS:
                _print_section(section)
        else:
            section = next(s for s in REFERENCE_SECTIONS if s.title == choice)
            _print_section(section)

        menus.confirm("Press Enter to continue...", default=True)


def _print_section(section) -> None:
    console = _console_module.console
    table = Table(
        title=f"[heading]{section.title}[/heading]",
        box=box.ROUNDED,
        border_style="cyan",
        show_lines=True,
        expand=False,
    )
    table.add_column("Command", style="code", min_width=35, no_wrap=True)
    table.add_column("Description", style="default", min_width=35)
    table.add_column("Example", style="dim", min_width=20)

    for entry in section.entries:
        table.add_row(
            entry.command,
            entry.description,
            entry.example or "",
        )

    console.print()
    console.print(table)
    console.print()
