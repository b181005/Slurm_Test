"""Reusable questionary menu helpers."""
from typing import Any

import questionary
from questionary import Style

MENU_STYLE = Style(
    [
        ("qmark", "fg:cyan bold"),
        ("question", "bold"),
        ("answer", "fg:cyan bold"),
        ("pointer", "fg:cyan bold"),
        ("highlighted", "fg:cyan bold"),
        ("selected", "fg:cyan"),
        ("separator", "fg:ansidefault"),
        ("instruction", "fg:ansigray"),
    ]
)


def select(prompt: str, choices: list[str | questionary.Choice]) -> str | None:
    """Show a selection menu. Returns None if the user cancels (Ctrl+C)."""
    try:
        result = questionary.select(prompt, choices=choices, style=MENU_STYLE).ask()
        return result
    except KeyboardInterrupt:
        return None


def confirm(prompt: str, default: bool = True) -> bool | None:
    """Show a yes/no confirmation. Returns None if the user cancels."""
    try:
        result = questionary.confirm(prompt, default=default, style=MENU_STYLE).ask()
        return result
    except KeyboardInterrupt:
        return None


def text(
    prompt: str,
    default: str = "",
    validate: Any = None,
    instruction: str = "",
) -> str | None:
    """Show a text input prompt. Returns None if the user cancels."""
    kwargs: dict[str, Any] = {"style": MENU_STYLE}
    if default:
        kwargs["default"] = default
    if validate:
        kwargs["validate"] = validate
    if instruction:
        kwargs["instruction"] = instruction
    try:
        result = questionary.text(prompt, **kwargs).ask()
        return result
    except KeyboardInterrupt:
        return None
