"""Command reference card data for Slurm on Princeton Adroit."""
from dataclasses import dataclass, field


@dataclass
class RefEntry:
    command: str
    description: str
    example: str | None = None


@dataclass
class RefSection:
    title: str
    entries: list[RefEntry] = field(default_factory=list)


REFERENCE_SECTIONS: list[RefSection] = [
    RefSection(
        title="Job Submission",
        entries=[
            RefEntry(
                command="sbatch job.sh",
                description="Submit a batch job script to the queue",
                example="sbatch my_analysis.sh",
            ),
            RefEntry(
                command="sbatch --partition=gpu job.sh",
                description="Submit to a specific partition",
                example="sbatch --partition=gpu train.sh",
            ),
            RefEntry(
                command="sbatch --time=02:00:00 job.sh",
                description="Override the time limit from the command line",
            ),
            RefEntry(
                command="srun [options] command",
                description="Run a command interactively or as an MPI launcher",
                example="srun --partition=gpu --gres=gpu:1 --pty bash",
            ),
        ],
    ),
    RefSection(
        title="Job Monitoring",
        entries=[
            RefEntry(
                command="squeue",
                description="Show all jobs in the queue",
            ),
            RefEntry(
                command="squeue -u $USER",
                description="Show only your jobs",
            ),
            RefEntry(
                command='squeue -u $USER --format="%.10i %.20j %.8T %.10M %.10l %R"',
                description="Custom formatted queue view (ID, name, state, time, limit, reason)",
            ),
            RefEntry(
                command="squeue -p gpu",
                description="Show jobs in a specific partition",
            ),
            RefEntry(
                command="sacct -u $USER",
                description="Show your recently completed jobs and their status",
            ),
            RefEntry(
                command="sacct -j JOBID --format=JobID,State,ExitCode,Elapsed,MaxRSS",
                description="Detailed accounting for a specific job",
                example="sacct -j 12345678 --format=JobID,State,ExitCode,Elapsed,MaxRSS",
            ),
            RefEntry(
                command="seff JOBID",
                description="Show CPU and memory efficiency for a completed job",
                example="seff 12345678",
            ),
        ],
    ),
    RefSection(
        title="Job Control",
        entries=[
            RefEntry(
                command="scancel JOBID",
                description="Cancel a specific job",
                example="scancel 12345678",
            ),
            RefEntry(
                command="scancel -u $USER",
                description="Cancel ALL your jobs",
            ),
            RefEntry(
                command="scancel -n JOBNAME",
                description="Cancel all your jobs with a specific name",
                example='scancel -n "my_training"',
            ),
            RefEntry(
                command="scontrol hold JOBID",
                description="Hold a pending job (prevents it from starting)",
            ),
            RefEntry(
                command="scontrol release JOBID",
                description="Release a held job back to the queue",
            ),
        ],
    ),
    RefSection(
        title="Cluster Information",
        entries=[
            RefEntry(
                command="sinfo",
                description="Show partition and node status",
            ),
            RefEntry(
                command="sinfo -p gpu",
                description="Show status of the gpu partition only",
            ),
            RefEntry(
                command='sinfo -o "%P %a %l %D %t %N"',
                description="Custom format: partition, avail, time limit, node count, state, nodes",
            ),
            RefEntry(
                command="scontrol show partition PARTNAME",
                description="Detailed information about a partition",
                example="scontrol show partition gpu",
            ),
            RefEntry(
                command="scontrol show job JOBID",
                description="Detailed information about a specific job",
            ),
        ],
    ),
    RefSection(
        title="Account and Priority",
        entries=[
            RefEntry(
                command="sshare -u $USER",
                description="Show your fair-share score (higher = more priority)",
            ),
            RefEntry(
                command="sprio -u $USER",
                description="Show the priority breakdown for your pending jobs",
            ),
            RefEntry(
                command="sacctmgr show user $USER",
                description="Show your Slurm account associations and limits",
            ),
        ],
    ),
    RefSection(
        title="Module System (Lmod)",
        entries=[
            RefEntry(
                command="module avail",
                description="List all available software modules",
            ),
            RefEntry(
                command="module avail KEYWORD",
                description="Search available modules by keyword",
                example="module avail python",
            ),
            RefEntry(
                command="module load MODULE",
                description="Load a software module",
                example="module load anaconda3/2023.9",
            ),
            RefEntry(
                command="module list",
                description="Show currently loaded modules",
            ),
            RefEntry(
                command="module unload MODULE",
                description="Unload a specific module",
            ),
            RefEntry(
                command="module purge",
                description="Unload ALL modules (use at start of every job script)",
            ),
            RefEntry(
                command="module spider PACKAGE",
                description="Search for a package across all modules",
                example="module spider pytorch",
            ),
        ],
    ),
    RefSection(
        title="Key #SBATCH Directives",
        entries=[
            RefEntry(command="#SBATCH --job-name=NAME", description="Set a name for your job (shown in squeue)"),
            RefEntry(command="#SBATCH --partition=PART", description="Choose a queue: serial, gpu, mig, class, all"),
            RefEntry(command="#SBATCH --time=HH:MM:SS", description="Maximum wall-clock time (job killed if exceeded)"),
            RefEntry(command="#SBATCH --mem-per-cpu=MB", description="Memory per CPU in megabytes (e.g. 4000 = 4 GB)"),
            RefEntry(command="#SBATCH --ntasks=N", description="Number of tasks/MPI ranks (default: 1)"),
            RefEntry(command="#SBATCH --cpus-per-task=N", description="CPU cores per task (for OpenMP / multi-threading)"),
            RefEntry(command="#SBATCH --nodes=N", description="Number of compute nodes"),
            RefEntry(command="#SBATCH --ntasks-per-node=N", description="MPI ranks per node"),
            RefEntry(command="#SBATCH --gres=gpu:N", description="Request N GPUs (for gpu/mig partition)"),
            RefEntry(command="#SBATCH --constraint=v100", description="Request a specific GPU type (v100 or a100)"),
            RefEntry(command="#SBATCH --output=FILE", description="Redirect stdout. Use %j for job ID"),
            RefEntry(command="#SBATCH --error=FILE", description="Redirect stderr (defaults to --output file)"),
            RefEntry(command="#SBATCH --mail-type=END,FAIL", description="Email on job end or failure"),
            RefEntry(command="#SBATCH --mail-user=EMAIL", description="Email address for notifications"),
            RefEntry(command="#SBATCH --array=1-100", description="Submit a job array of 100 independent jobs"),
        ],
    ),
    RefSection(
        title="Useful Environment Variables (inside jobs)",
        entries=[
            RefEntry(command="$SLURM_JOB_ID", description="Your job's numeric ID"),
            RefEntry(command="$SLURM_JOB_NAME", description="The --job-name you set"),
            RefEntry(command="$SLURM_NTASKS", description="Total number of tasks allocated"),
            RefEntry(command="$SLURM_CPUS_PER_TASK", description="CPUs per task allocated"),
            RefEntry(command="$SLURM_NNODES", description="Number of nodes allocated"),
            RefEntry(command="$SLURMD_NODENAME", description="The compute node this task is running on"),
            RefEntry(command="$SLURM_SUBMIT_DIR", description="Directory where sbatch was run"),
            RefEntry(command="$SLURM_ARRAY_TASK_ID", description="Task ID within a job array (0-based)"),
            RefEntry(command="$CUDA_VISIBLE_DEVICES", description="GPU IDs allocated to this job (set by Slurm)"),
        ],
    ),
]
