from rich.console import Console
from rich.theme import Theme

_THEME = Theme(
    {
        "title": "bold cyan",
        "subtitle": "dim cyan",
        "heading": "bold yellow",
        "code": "bold green",
        "tip": "bold magenta",
        "success": "bold green",
        "error": "bold red",
        "warning": "yellow",
        "info": "cyan",
        "dim": "dim",
    }
)

# Shared console instance used across all modules
console: Console = Console(theme=_THEME, highlight=False)


def set_no_color(no_color: bool) -> None:
    global console
    console = Console(theme=_THEME, highlight=False, no_color=no_color)
