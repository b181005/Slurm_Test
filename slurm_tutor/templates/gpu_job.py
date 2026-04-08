GPU_JOB_TEMPLATE = """\
#!/bin/bash
#SBATCH --job-name={job_name}
#SBATCH --partition={partition}
#SBATCH --gres=gpu:{num_gpus}{constraint_line}
#SBATCH --cpus-per-task={cpus_per_task}
#SBATCH --time={time_limit}
#SBATCH --mem-per-cpu={mem_per_cpu}
#SBATCH --output={output_file}{email_block}

# ── Environment Setup ────────────────────────────────────
module purge
{cuda_module_line}

# ── Verify GPU allocation ────────────────────────────────
echo "CUDA_VISIBLE_DEVICES: $CUDA_VISIBLE_DEVICES"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader

# ── Your Commands ────────────────────────────────────────
{exec_block}
"""


def build_gpu_script(ctx: dict) -> str:
    constraint_line = ""
    gpu_type = ctx.get("gpu_type", "any")
    if gpu_type and gpu_type != "any":
        constraint_line = f"\n#SBATCH --constraint={gpu_type}"

    cuda_version = ctx.get("cuda_version", "skip")
    if cuda_version and cuda_version != "skip":
        cuda_module_line = f"module load cudatoolkit/{cuda_version}"
    else:
        cuda_module_line = "# module load cudatoolkit/X.Y  # Uncomment and set your CUDA version"

    email_block = _build_email_block(ctx.get("email", ""))

    return GPU_JOB_TEMPLATE.format(
        job_name=ctx["job_name"],
        partition=ctx["partition"],
        num_gpus=ctx.get("num_gpus", "1"),
        constraint_line=constraint_line,
        cpus_per_task=ctx.get("cpus_per_task", "4"),
        time_limit=ctx["time_limit"],
        mem_per_cpu=ctx["mem_per_cpu"],
        output_file=ctx["output_file"],
        email_block=email_block,
        cuda_module_line=cuda_module_line,
        exec_block=ctx["exec_block"],
    )


def _build_email_block(email: str) -> str:
    if not email:
        return ""
    return (
        f"\n#SBATCH --mail-type=BEGIN,END,FAIL"
        f"\n#SBATCH --mail-user={email}"
    )
