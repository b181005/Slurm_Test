"""Quiz presenter and scorer."""
import questionary

from slurm_tutor.data.quizzes import Quiz, QUIZZES
from slurm_tutor.data.lessons import MODULES
from slurm_tutor.ui import console as _console_module
from slurm_tutor.ui import menus, panels


def run_quizzes_menu() -> None:
    """Top-level quizzes menu: pick a module, then pick a quiz."""
    while True:
        # Collect all available quizzes across all modules
        quiz_choices = []
        quiz_ids = []
        for module in MODULES:
            for lesson in module.lessons:
                if lesson.quiz_id and lesson.quiz_id in QUIZZES:
                    quiz_choices.append(f"[dim]{module.title}[/dim] — {lesson.title}")
                    quiz_ids.append(lesson.quiz_id)

        if not quiz_choices:
            _console_module.console.print("[warning]No quizzes available.[/warning]")
            return

        quiz_choices.append("← Back to Main Menu")
        selection = menus.select("Choose a quiz:", quiz_choices)

        if selection is None or selection == "← Back to Main Menu":
            return

        idx = quiz_choices.index(selection)
        if idx < len(quiz_ids):
            run_quiz(QUIZZES[quiz_ids[idx]])


def run_quiz(quiz: Quiz) -> None:
    """Run a single quiz and display the score."""
    console = _console_module.console
    console.print()
    panels.print_section_header(f"Quiz: {quiz.title}")

    score = 0
    total = len(quiz.questions)

    for i, q in enumerate(quiz.questions, start=1):
        panels.print_quiz_question(i, total, q.question, q.choices)

        try:
            answer = questionary.select(
                "Your answer:",
                choices=q.choices,
                style=menus.MENU_STYLE,
            ).ask()
        except KeyboardInterrupt:
            console.print("\n[dim]Quiz interrupted.[/dim]")
            return

        if answer is None:
            console.print("\n[dim]Quiz cancelled.[/dim]")
            return

        correct = q.choices.index(answer) == q.correct_index
        if correct:
            score += 1

        panels.print_quiz_result(correct, q.explanation)

        if i < total:
            cont = menus.confirm("Next question?", default=True)
            if not cont:
                break

    panels.print_quiz_score(score, total)
