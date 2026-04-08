"""Main App class and top-level menu loop."""
import json
import sys
from pathlib import Path

from slurm_tutor.data.lessons import MODULES
from slurm_tutor.ui import console as _console_module
from slurm_tutor.ui import menus, panels
from slurm_tutor.modules.lesson_runner import run_lessons
from slurm_tutor.modules.quiz_runner import run_quizzes_menu
from slurm_tutor.modules.script_generator import run_script_generator
from slurm_tutor.modules.reference_viewer import run_reference_viewer

PROGRESS_FILE = Path.home() / ".slurm_tutor_progress.json"

MAIN_MENU_CHOICES = [
    "Lessons           — Step-by-step guided lessons (start here)",
    "Script Generator  — Build a ready-to-submit Slurm batch script",
    "Command Reference — Quick-reference card for Slurm commands",
    "Quizzes           — Test your knowledge",
    "Adroit Tips       — Princeton-specific guidance and gotchas",
    "Quit",
]


class App:
    def __init__(self, no_color: bool = False) -> None:
        _console_module.set_no_color(no_color)
        self.console = _console_module.console
        self.progress: dict[str, bool] = self._load_progress()

    def run(self) -> None:
        panels.print_banner()
        self._show_overall_progress()

        while True:
            choice = menus.select("What would you like to do?", MAIN_MENU_CHOICES)

            if choice is None or choice.startswith("Quit"):
                self._save_progress()
                self.console.print("\n[dim]Goodbye! Good luck on Adroit.[/dim]\n")
                sys.exit(0)
            elif choice.startswith("Lessons"):
                run_lessons(MODULES, self.progress)
                self._save_progress()
            elif choice.startswith("Script Generator"):
                run_script_generator()
            elif choice.startswith("Command Reference"):
                run_reference_viewer()
            elif choice.startswith("Quizzes"):
                run_quizzes_menu()
            elif choice.startswith("Adroit Tips"):
                panels.print_adroit_tips()
                menus.confirm("Press Enter to return to the main menu...", default=True)

            self._show_overall_progress()

    def _show_overall_progress(self) -> None:
        total_lessons = sum(len(m.lessons) for m in MODULES)
        done = sum(1 for v in self.progress.values() if v)
        if done > 0:
            self.console.print(
                f"\n  [dim]Overall progress:[/dim] "
                f"[cyan]{done}[/cyan][dim]/{total_lessons} lessons completed[/dim]\n"
            )

    def _load_progress(self) -> dict[str, bool]:
        try:
            if PROGRESS_FILE.exists():
                data = json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    return data
        except Exception:
            pass
        return {}

    def _save_progress(self) -> None:
        try:
            PROGRESS_FILE.write_text(
                json.dumps(self.progress, indent=2), encoding="utf-8"
            )
        except Exception:
            pass


def main() -> None:
    """Entry point for the 'slurm-tutor' console script."""
    try:
        App().run()
    except KeyboardInterrupt:
        print("\nGoodbye!")
        sys.exit(0)
