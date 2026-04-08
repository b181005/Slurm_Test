"""Interactive wizard that builds Slurm batch scripts."""
import re
from pathlib import Path

from slurm_tutor.ui import console as _console_module
from slurm_tutor.ui import menus, panels
from slurm_tutor.templates.cpu_serial import build_cpu_serial_script
from slurm_tutor.templates.gpu_job import build_gpu_script
from slurm_tutor.templates.mpi_job import build_mpi_script
from slurm_tutor.templates.conda_job import build_conda_script
from slurm_tutor.templates.hybrid_gpu_conda import build_hybrid_script

JOB_TYPES = [
    "Serial CPU job",
    "GPU job",
    "MPI parallel job",
    "Python / Conda job",
    "Hybrid GPU + Conda job",
    "← Back to Main Menu",
]


def run_script_generator() -> None:
    """Top-level script generator menu."""
    console = _console_module.console

    while True:
        panels.print_section_header("Slurm Script Generator")
        console.print(
            "  Answer a few questions and I'll generate a ready-to-submit Slurm script.\n"
        )

        job_type = menus.select("What kind of job do you want to run?", JOB_TYPES)
        if job_type is None or job_type == "← Back to Main Menu":
            return

        ctx = _ask_common_preamble(job_type)
        if ctx is None:
            continue  # User cancelled during preamble

        script: str | None = None

        if job_type == "Serial CPU job":
            ctx = _ask_cpu_serial(ctx)
            if ctx:
                script = build_cpu_serial_script(ctx)
        elif job_type == "GPU job":
            ctx = _ask_gpu(ctx)
            if ctx:
                script = build_gpu_script(ctx)
        elif job_type == "MPI parallel job":
            ctx = _ask_mpi(ctx)
            if ctx:
                script = build_mpi_script(ctx)
        elif job_type == "Python / Conda job":
            ctx = _ask_conda(ctx)
            if ctx:
                script = build_conda_script(ctx)
        elif job_type == "Hybrid GPU + Conda job":
            ctx = _ask_gpu(ctx)
            if ctx:
                ctx = _ask_conda(ctx)
            if ctx:
                script = build_hybrid_script(ctx)

        if script:
            panels.print_script(script)
            _offer_save(script, ctx.get("job_name", "job"))


# ─────────────────────────────────────────────────────────────────────────────
# Preamble (common to all job types)
# ─────────────────────────────────────────────────────────────────────────────

def _ask_common_preamble(job_type: str) -> dict | None:
    console = _console_module.console
    console.print(f"\n[heading]Step 1/2 — Common settings for: {job_type}[/heading]\n")

    job_name = menus.text(
        "Job name (no spaces):",
        default="my_job",
        validate=lambda v: True if re.match(r"^\S+$", v) else "No spaces allowed",
    )
    if job_name is None:
        return None

    # Partition choices depend on job type
    if "GPU" in job_type or "Conda" in job_type and "GPU" in job_type:
        partition_choices = ["gpu", "mig", "class", "serial", "all"]
    elif "GPU" in job_type:
        partition_choices = ["gpu", "mig", "class", "all"]
    else:
        partition_choices = ["serial", "class", "all", "gpu"]

    partition = menus.select("Partition to use:", partition_choices)
    if partition is None:
        return None

    time_limit = menus.text(
        "Wall-clock time limit:",
        default="01:00:00",
        instruction="(format: HH:MM:SS or D-HH:MM:SS)",
        validate=_validate_time,
    )
    if time_limit is None:
        return None

    mem_per_cpu = menus.text(
        "Memory per CPU (MB):",
        default="4000",
        validate=_validate_positive_int,
    )
    if mem_per_cpu is None:
        return None

    email = menus.text(
        "Email for notifications (leave blank to skip):",
        default="",
    )
    if email is None:
        email = ""

    output_file = menus.text(
        "Output log filename:",
        default=f"slurm-%j.out",
    )
    if output_file is None:
        return None

    return {
        "job_name": job_name,
        "partition": partition,
        "time_limit": time_limit,
        "mem_per_cpu": mem_per_cpu,
        "email": email.strip(),
        "output_file": output_file,
    }


# ─────────────────────────────────────────────────────────────────────────────
# Job-type-specific questions
# ─────────────────────────────────────────────────────────────────────────────

def _ask_cpu_serial(ctx: dict) -> dict | None:
    _console_module.console.print("\n[heading]Step 2/2 — CPU job settings[/heading]\n")

    cpus = menus.text(
        "Number of CPU cores:",
        default="1",
        validate=_validate_positive_int,
    )
    if cpus is None:
        return None

    exec_block = menus.text(
        "Command(s) to run:",
        default="echo 'Hello from Adroit!'",
        instruction="(e.g. python script.py)",
    )
    if exec_block is None:
        return None

    ctx["cpus_per_task"] = cpus
    ctx["exec_block"] = exec_block
    return ctx


def _ask_gpu(ctx: dict) -> dict | None:
    _console_module.console.print("\n[heading]GPU settings[/heading]\n")

    num_gpus = menus.select("Number of GPUs:", ["1", "2", "4"])
    if num_gpus is None:
        return None

    gpu_type = menus.select(
        "GPU type preference:",
        ["any (fastest queue)", "v100", "a100"],
    )
    if gpu_type is None:
        return None
    gpu_type = "any" if gpu_type.startswith("any") else gpu_type

    cuda_version = menus.select(
        "CUDA toolkit version:",
        ["12.4", "12.1", "11.8", "skip (set manually)"],
    )
    if cuda_version is None:
        return None
    cuda_version = "skip" if cuda_version.startswith("skip") else cuda_version

    cpus = menus.text(
        "CPUs per task (for data loading threads):",
        default="4",
        validate=_validate_positive_int,
    )
    if cpus is None:
        return None

    if "exec_block" not in ctx:
        exec_block = menus.text(
            "Command(s) to run:",
            default="python train.py",
            instruction="(e.g. python train.py --epochs 10)",
        )
        if exec_block is None:
            return None
        ctx["exec_block"] = exec_block

    ctx["num_gpus"] = num_gpus
    ctx["gpu_type"] = gpu_type
    ctx["cuda_version"] = cuda_version
    ctx["cpus_per_task"] = cpus
    return ctx


def _ask_mpi(ctx: dict) -> dict | None:
    _console_module.console.print("\n[heading]Step 2/2 — MPI job settings[/heading]\n")

    num_nodes = menus.text(
        "Number of nodes:",
        default="2",
        validate=_validate_positive_int,
    )
    if num_nodes is None:
        return None

    tasks_per_node = menus.text(
        "MPI tasks (ranks) per node:",
        default="8",
        validate=_validate_positive_int,
    )
    if tasks_per_node is None:
        return None

    cpus_per_task = menus.text(
        "CPUs per task (1 for pure MPI, >1 for hybrid MPI+OpenMP):",
        default="1",
        validate=_validate_positive_int,
    )
    if cpus_per_task is None:
        return None

    mpi_impl = menus.select("MPI implementation:", ["OpenMPI", "MPICH"])
    if mpi_impl is None:
        return None

    exec_block = menus.text(
        "Command(s) to run (srun is added automatically):",
        default="srun ./my_mpi_program",
        instruction="(e.g. srun python mpi_script.py)",
    )
    if exec_block is None:
        return None

    ctx["num_nodes"] = num_nodes
    ctx["tasks_per_node"] = tasks_per_node
    ctx["cpus_per_task"] = cpus_per_task
    ctx["mpi_impl"] = mpi_impl.lower()
    ctx["exec_block"] = exec_block
    return ctx


def _ask_conda(ctx: dict) -> dict | None:
    _console_module.console.print("\n[heading]Python / Conda settings[/heading]\n")

    conda_env = menus.text(
        "Conda environment name:",
        default="myenv",
        validate=lambda v: True if v.strip() else "Environment name cannot be empty",
    )
    if conda_env is None:
        return None

    python_script = menus.text(
        "Python script to run:",
        default="script.py",
        validate=lambda v: True if v.strip() else "Script name cannot be empty",
    )
    if python_script is None:
        return None

    extra_args = menus.text(
        "Extra arguments to pass to the script (leave blank for none):",
        default="",
    )
    if extra_args is None:
        extra_args = ""

    ctx["conda_env"] = conda_env
    ctx["python_script"] = python_script
    ctx["extra_args"] = extra_args
    return ctx


# ─────────────────────────────────────────────────────────────────────────────
# Save to disk
# ─────────────────────────────────────────────────────────────────────────────

def _offer_save(script: str, job_name: str) -> None:
    console = _console_module.console
    save = menus.confirm("Save this script to a file?", default=True)
    if not save:
        return

    default_name = f"{job_name}.sh"
    filename = menus.text("Filename:", default=default_name)
    if not filename:
        return

    path = Path(filename)
    try:
        path.write_text(script, encoding="utf-8")
        console.print(f"\n[success]Script saved to: {path.resolve()}[/success]\n")
        console.print(
            f"  To submit: [code]sbatch {path.name}[/code]\n"
            f"  To monitor: [code]squeue -u $USER[/code]\n"
        )
    except OSError as e:
        console.print(f"\n[error]Could not save file: {e}[/error]\n")


# ─────────────────────────────────────────────────────────────────────────────
# Validators
# ─────────────────────────────────────────────────────────────────────────────

def _validate_time(val: str) -> bool | str:
    if re.match(r"^\d{1,2}:\d{2}:\d{2}$", val) or re.match(r"^\d+-\d{2}:\d{2}:\d{2}$", val):
        return True
    return "Enter time as HH:MM:SS or D-HH:MM:SS (e.g. 02:00:00)"


def _validate_positive_int(val: str) -> bool | str:
    if val.isdigit() and int(val) > 0:
        return True
    return "Enter a positive whole number"
