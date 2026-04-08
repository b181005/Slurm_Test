CPU_SERIAL_TEMPLATE = """\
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

# ── Your Commands ────────────────────────────────────────
{exec_block}
"""


def build_cpu_serial_script(ctx: dict) -> str:
    email_block = _build_email_block(ctx.get("email", ""))
    return CPU_SERIAL_TEMPLATE.format(
        job_name=ctx["job_name"],
        partition=ctx["partition"],
        cpus_per_task=ctx.get("cpus_per_task", "1"),
        time_limit=ctx["time_limit"],
        mem_per_cpu=ctx["mem_per_cpu"],
        output_file=ctx["output_file"],
        email_block=email_block,
        exec_block=ctx["exec_block"],
    )


def _build_email_block(email: str) -> str:
    if not email:
        return ""
    return (
        f"\n#SBATCH --mail-type=BEGIN,END,FAIL"
        f"\n#SBATCH --mail-user={email}"
    )
