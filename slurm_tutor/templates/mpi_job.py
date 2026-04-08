MPI_JOB_TEMPLATE = """\
#!/bin/bash
#SBATCH --job-name={job_name}
#SBATCH --partition={partition}
#SBATCH --nodes={num_nodes}
#SBATCH --ntasks-per-node={tasks_per_node}
#SBATCH --cpus-per-task={cpus_per_task}
#SBATCH --time={time_limit}
#SBATCH --mem-per-cpu={mem_per_cpu}
#SBATCH --output={output_file}{email_block}

# ── Environment Setup ────────────────────────────────────
module purge
{mpi_module_line}

# ── Job Info ─────────────────────────────────────────────
echo "Nodes: $SLURM_NNODES"
echo "Total tasks: $SLURM_NTASKS"
echo "Tasks per node: $SLURM_NTASKS_PER_NODE"

# ── Your Commands ────────────────────────────────────────
{exec_block}
"""


def build_mpi_script(ctx: dict) -> str:
    mpi_impl = ctx.get("mpi_impl", "openmpi")
    if mpi_impl == "openmpi":
        mpi_module_line = "module load openmpi/gcc/4.1.2   # Adjust version as needed"
    else:
        mpi_module_line = "module load mpich/gcc/4.0        # Adjust version as needed"

    email_block = _build_email_block(ctx.get("email", ""))

    return MPI_JOB_TEMPLATE.format(
        job_name=ctx["job_name"],
        partition=ctx["partition"],
        num_nodes=ctx.get("num_nodes", "2"),
        tasks_per_node=ctx.get("tasks_per_node", "8"),
        cpus_per_task=ctx.get("cpus_per_task", "1"),
        time_limit=ctx["time_limit"],
        mem_per_cpu=ctx["mem_per_cpu"],
        output_file=ctx["output_file"],
        email_block=email_block,
        mpi_module_line=mpi_module_line,
        exec_block=ctx["exec_block"],
    )


def _build_email_block(email: str) -> str:
    if not email:
        return ""
    return (
        f"\n#SBATCH --mail-type=BEGIN,END,FAIL"
        f"\n#SBATCH --mail-user={email}"
    )
