"""Rich Panel and Table renderers for lessons, tips, and banners."""
from rich.panel import Panel
from rich.syntax import Syntax
from rich.table import Table
from rich import box

from slurm_tutor.ui.console import console


def print_banner() -> None:
    console.print()
    console.print(
        Panel(
            "[title]Slurm + Princeton Adroit HPC — Interactive Tutor[/title]\n"
            "[subtitle]Learn HPC from scratch, step by step[/subtitle]\n\n"
            "[dim]No HPC account needed  |  Use arrow keys to navigate  |  Ctrl+C to go back[/dim]",
            box=box.DOUBLE_EDGE,
            border_style="cyan",
            padding=(1, 4),
        )
    )
    console.print()


def print_lesson_step(
    step_num: int,
    total_steps: int,
    title: str,
    body: str,
    code: str | None,
    tip: str | None,
) -> None:
    console.print()
    console.print(
        Panel(
            f"[heading]{title}[/heading]\n\n{body}",
            title=f"[dim]Step {step_num}/{total_steps}[/dim]",
            border_style="cyan",
            padding=(1, 2),
        )
    )
    if code:
        console.print(
            Panel(
                Syntax(code, "bash", theme="monokai", word_wrap=True),
                title="[code]Example[/code]",
                border_style="green",
                padding=(0, 1),
            )
        )
    if tip:
        console.print(
            Panel(
                f"[tip]{tip}[/tip]",
                title="[tip] Adroit Tip [/tip]",
                border_style="magenta",
                padding=(0, 2),
            )
        )
    console.print()


def print_quiz_question(
    num: int, total: int, question: str, choices: list[str]
) -> None:
    console.print()
    console.print(
        Panel(
            f"[heading]{question}[/heading]",
            title=f"[dim]Question {num}/{total}[/dim]",
            border_style="yellow",
            padding=(1, 2),
        )
    )


def print_quiz_result(correct: bool, explanation: str) -> None:
    if correct:
        console.print(
            Panel(
                f"[success]Correct![/success]\n\n{explanation}",
                border_style="green",
                padding=(0, 2),
            )
        )
    else:
        console.print(
            Panel(
                f"[error]Not quite.[/error]\n\n{explanation}",
                border_style="red",
                padding=(0, 2),
            )
        )
    console.print()


def print_quiz_score(score: int, total: int) -> None:
    pct = int(score / total * 100) if total else 0
    color = "green" if pct >= 70 else "yellow" if pct >= 50 else "red"
    console.print(
        Panel(
            f"[{color}]You scored {score}/{total} ({pct}%)[/{color}]",
            title="[heading]Quiz Complete[/heading]",
            border_style=color,
            padding=(1, 2),
        )
    )
    console.print()


def print_script(script: str) -> None:
    console.print()
    console.print(
        Panel(
            Syntax(script, "bash", theme="monokai", line_numbers=True, word_wrap=True),
            title="[code]Generated Slurm Script[/code]",
            border_style="green",
            padding=(0, 1),
        )
    )
    console.print()


def print_adroit_tips() -> None:
    table = Table(
        title="Princeton Adroit — Key Tips & Gotchas",
        box=box.ROUNDED,
        border_style="magenta",
        show_lines=True,
    )
    table.add_column("Topic", style="bold cyan", min_width=20)
    table.add_column("Details", style="default")

    tips = [
        (
            "Login node etiquette",
            "NEVER run compute jobs directly on adroit.princeton.edu.\n"
            "The login node is shared — heavy processes will be killed and your account may be suspended.\n"
            "Always use sbatch or srun.",
        ),
        (
            "Partitions overview",
            "[bold]serial[/bold]  — Single-node CPU jobs, long wall times (up to 5 days)\n"
            "[bold]gpu[/bold]     — GPU jobs (V100 / A100), max 3 days\n"
            "[bold]mig[/bold]     — MIG-sliced A100s for small GPU jobs, faster queue\n"
            "[bold]class[/bold]   — Priority access for coursework\n"
            "[bold]all[/bold]     — Any available node (good for testing)",
        ),
        (
            "Default time limits",
            "If you omit --time, Slurm uses partition defaults (often 1 hour on gpu).\n"
            "Always set --time explicitly to avoid your job being cut short.",
        ),
        (
            "Storage locations",
            "[bold]/home/[user][/bold]         — Small quota (~10 GB), backed up\n"
            "[bold]/scratch/gpfs/[user][/bold] — Large scratch space, NOT backed up\n"
            "[bold]/projects/[group][/bold]    — Shared project storage\n"
            "Run large jobs from /scratch/gpfs, not /home.",
        ),
        (
            "Connecting to Adroit",
            "SSH: ssh [netid]@adroit.princeton.edu\n"
            "VPN required when off-campus (use GlobalProtect)\n"
            "SSH key setup recommended: ssh-keygen, then copy to Adroit",
        ),
        (
            "Module system",
            "Always run 'module purge' at the start of job scripts\n"
            "to avoid inheriting modules from your login session.\n"
            "Then load only what you need.",
        ),
        (
            "Checking fair-share",
            "sshare -u $USER — shows your current fair-share score\n"
            "High usage recently = lower priority in queue",
        ),
    ]

    for topic, detail in tips:
        table.add_row(topic, detail)

    console.print()
    console.print(table)
    console.print()


def print_section_header(title: str) -> None:
    console.print()
    console.rule(f"[heading]{title}[/heading]", style="cyan")
    console.print()


def print_module_progress(title: str, completed: int, total: int) -> None:
    bar_width = 20
    filled = int(bar_width * completed / total) if total else 0
    bar = "█" * filled + "░" * (bar_width - filled)
    pct = int(completed / total * 100) if total else 0
    console.print(f"  [cyan]{bar}[/cyan] {completed}/{total} ({pct}%)  [dim]{title}[/dim]")
