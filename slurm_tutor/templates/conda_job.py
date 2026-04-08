CONDA_JOB_TEMPLATE = """\
#!/bin/bash
#SBATCH --job-name={job_name}
#SBATCH --partition={partition}
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task={cpus_per_task}
#SBATCH --time={time_limit}
#SBATCH --mem-per-cpu={mem_per_cpu}
#SBATCH --output={output_file}{email_block}

# ── Environment Setup ────────────────────────────────────
module purge
module load anaconda3/2023.9   # Adjust version as needed

conda activate {conda_env}

# ── Your Commands ────────────────────────────────────────
cd $SLURM_SUBMIT_DIR

python {python_script}{extra_args}
"""


def build_conda_script(ctx: dict) -> str:
    extra_args = ""
    args = ctx.get("extra_args", "").strip()
    if args:
        extra_args = f" {args}"

    email_block = _build_email_block(ctx.get("email", ""))

    return CONDA_JOB_TEMPLATE.format(
        job_name=ctx["job_name"],
        partition=ctx["partition"],
        cpus_per_task=ctx.get("cpus_per_task", "1"),
        time_limit=ctx["time_limit"],
        mem_per_cpu=ctx["mem_per_cpu"],
        output_file=ctx["output_file"],
        email_block=email_block,
        conda_env=ctx["conda_env"],
        python_script=ctx["python_script"],
        extra_args=extra_args,
    )


def _build_email_block(email: str) -> str:
    if not email:
        return ""
    return (
        f"\n#SBATCH --mail-type=BEGIN,END,FAIL"
        f"\n#SBATCH --mail-user={email}"
    )
