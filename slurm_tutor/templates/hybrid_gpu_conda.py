HYBRID_GPU_CONDA_TEMPLATE = """\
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
module load anaconda3/2023.9   # Adjust version as needed
{cuda_module_line}

conda activate {conda_env}

# ── Verify GPU allocation ────────────────────────────────
echo "CUDA_VISIBLE_DEVICES: $CUDA_VISIBLE_DEVICES"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader

# ── Your Commands ────────────────────────────────────────
cd $SLURM_SUBMIT_DIR

python {python_script}{extra_args}
"""


def build_hybrid_script(ctx: dict) -> str:
    constraint_line = ""
    gpu_type = ctx.get("gpu_type", "any")
    if gpu_type and gpu_type != "any":
        constraint_line = f"\n#SBATCH --constraint={gpu_type}"

    cuda_version = ctx.get("cuda_version", "skip")
    if cuda_version and cuda_version != "skip":
        cuda_module_line = f"module load cudatoolkit/{cuda_version}"
    else:
        cuda_module_line = "# module load cudatoolkit/X.Y  # Uncomment and set your CUDA version"

    extra_args = ""
    args = ctx.get("extra_args", "").strip()
    if args:
        extra_args = f" {args}"

    email_block = _build_email_block(ctx.get("email", ""))

    return HYBRID_GPU_CONDA_TEMPLATE.format(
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
