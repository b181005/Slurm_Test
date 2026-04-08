"""Step-by-step lesson renderer."""
from slurm_tutor.data.lessons import Lesson, Module
from slurm_tutor.data.quizzes import QUIZZES
from slurm_tutor.ui import console as _console_module
from slurm_tutor.ui import menus
from slurm_tutor.ui import panels
from slurm_tutor.modules.quiz_runner import run_quiz


def run_lessons(modules: list[Module], progress: dict[str, bool]) -> None:
    """Top-level lessons menu: module picker → lesson picker → steps."""
    while True:
        # Build module choices with progress indicator
        choices = []
        for mod in modules:
            done = sum(1 for l in mod.lessons if progress.get(l.id, False))
            total = len(mod.lessons)
            bar = _progress_bar(done, total)
            choices.append(f"{bar}  {mod.title}")
        choices.append("← Back to Main Menu")

        selection = menus.select("Choose a module:", choices)
        if selection is None or selection == "← Back to Main Menu":
            return

        # Find the chosen module
        mod_idx = choices.index(selection)
        if mod_idx >= len(modules):
            return
        module = modules[mod_idx]

        _run_module(module, progress)


def _run_module(module: Module, progress: dict[str, bool]) -> None:
    """Lesson picker within a module."""
    while True:
        panels.print_section_header(module.title)
        _console_module.console.print(f"  [dim]{module.description}[/dim]\n")

        choices = []
        for lesson in module.lessons:
            done_mark = "[green]✓[/green] " if progress.get(lesson.id, False) else "  "
            choices.append(f"{done_mark}{lesson.title}  [dim]— {lesson.summary}[/dim]")
        choices.append("← Back to Modules")

        selection = menus.select("Choose a lesson:", choices)
        if selection is None or selection == "← Back to Modules":
            return

        lesson_idx = choices.index(selection)
        if lesson_idx >= len(module.lessons):
            return
        lesson = module.lessons[lesson_idx]

        _run_lesson(lesson, progress)


def _run_lesson(lesson: Lesson, progress: dict[str, bool]) -> None:
    """Render lesson steps one at a time, then optionally run the quiz."""
    console = _console_module.console
    total = len(lesson.steps)

    for i, step in enumerate(lesson.steps, start=1):
        panels.print_lesson_step(
            step_num=i,
            total_steps=total,
            title=step.title,
            body=step.body,
            code=step.code,
            tip=step.tip,
        )
        if i < total:
            ans = menus.confirm(f"Continue to step {i + 1}/{total}?", default=True)
            if ans is False or ans is None:
                return
        else:
            console.print("[dim]End of lesson.[/dim]\n")

    # Mark lesson complete
    progress[lesson.id] = True

    # Offer quiz if available
    if lesson.quiz_id and lesson.quiz_id in QUIZZES:
        take_quiz = menus.confirm("Take the quiz for this lesson?", default=True)
        if take_quiz:
            run_quiz(QUIZZES[lesson.quiz_id])


def _progress_bar(done: int, total: int, width: int = 10) -> str:
    if total == 0:
        return "░" * width
    filled = int(width * done / total)
    return "[green]" + "█" * filled + "[/green]" + "░" * (width - filled)
