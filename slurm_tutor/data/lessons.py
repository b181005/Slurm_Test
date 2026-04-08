"""All lesson content for the Slurm + Adroit interactive tutor."""
from dataclasses import dataclass, field


@dataclass
class LessonStep:
    title: str
    body: str
    code: str | None = None
    tip: str | None = None


@dataclass
class Lesson:
    id: str
    title: str
    summary: str
    steps: list[LessonStep] = field(default_factory=list)
    quiz_id: str | None = None


@dataclass
class Module:
    id: str
    title: str
    description: str
    lessons: list[Lesson] = field(default_factory=list)


# ─────────────────────────────────────────────────────────────────────────────
# MODULE 1: Basic Slurm Commands
# ─────────────────────────────────────────────────────────────────────────────

_M1_L1 = Lesson(
    id="m1_l1_what_is_hpc",
    title="What is HPC and Adroit?",
    summary="Understand what a cluster is, and how Princeton Adroit is organized.",
    quiz_id="quiz_m1_l1",
    steps=[
        LessonStep(
            title="What is a Compute Cluster?",
            body=(
                "A [bold]High Performance Computing (HPC) cluster[/bold] is a collection of "
                "computers (called [bold]nodes[/bold]) connected by a fast network and managed "
                "as a single system.\n\n"
                "Unlike your laptop, which has a handful of CPU cores and one GPU, a cluster "
                "might have [bold]hundreds of nodes[/bold], each with dozens of cores — giving "
                "you enormous computing power for scientific workloads.\n\n"
                "[bold]Princeton Adroit[/bold] is one of Princeton's HPC clusters. It is "
                "designed for learning and research, and is a great starting point for new "
                "HPC users."
            ),
            tip="Adroit is located at adroit.princeton.edu. You connect via SSH from your laptop.",
        ),
        LessonStep(
            title="Login Nodes vs. Compute Nodes",
            body=(
                "Adroit has two types of nodes:\n\n"
                "  [bold]Login node[/bold] (adroit.princeton.edu)\n"
                "  • Where you land when you SSH in\n"
                "  • Shared by [bold]all users simultaneously[/bold]\n"
                "  • For editing files, submitting jobs, checking results — NOT for computing\n\n"
                "  [bold]Compute nodes[/bold]\n"
                "  • Dedicated machines that actually run your code\n"
                "  • You never SSH directly into them; Slurm handles that\n"
                "  • Each compute node has many CPU cores and/or GPUs"
            ),
            code="ssh your_netid@adroit.princeton.edu",
            tip=(
                "NEVER run heavy computations on the login node. "
                "It is shared by everyone and your job will be killed — plus it slows down the system for all users."
            ),
        ),
        LessonStep(
            title="What is Slurm?",
            body=(
                "[bold]Slurm[/bold] (Simple Linux Utility for Resource Management) is the "
                "[bold]job scheduler[/bold] that manages Adroit's compute nodes.\n\n"
                "Think of Slurm as a queue manager for a very busy restaurant:\n"
                "  • You place an [bold]order (job)[/bold] describing what you need\n"
                "  • Slurm puts your order in a [bold]queue[/bold]\n"
                "  • When a table (node) is free that fits your order, Slurm seats you\n"
                "  • When you're done, the table is freed for the next customer\n\n"
                "This ensures fair access to shared resources across all users."
            ),
        ),
        LessonStep(
            title="Partitions: Different Queues for Different Needs",
            body=(
                "Slurm organizes compute nodes into [bold]partitions[/bold] (also called queues). "
                "On Adroit, the key partitions are:\n\n"
                "  [bold cyan]serial[/bold cyan]   — Single-node CPU jobs. Long wall times (up to 5 days).\n"
                "  [bold cyan]gpu[/bold cyan]      — GPU nodes with NVIDIA V100 and A100 cards.\n"
                "  [bold cyan]mig[/bold cyan]      — Sliced A100 GPUs (MIG mode) for small GPU jobs.\n"
                "  [bold cyan]class[/bold cyan]    — Reserved for course assignments; higher priority.\n"
                "  [bold cyan]all[/bold cyan]      — Any available node. Good for testing.\n\n"
                "You choose a partition with [code]--partition[/code] in your job script."
            ),
            code="#SBATCH --partition=gpu",
            tip="When in doubt, start with the 'serial' partition for CPU work and 'gpu' for GPU work.",
        ),
    ],
)

_M1_L2 = Lesson(
    id="m1_l2_job_script",
    title="Writing Your First Job Script",
    summary="Learn the structure of a Slurm batch script and what #SBATCH directives do.",
    quiz_id="quiz_m1_l2",
    steps=[
        LessonStep(
            title="What is a Job Script?",
            body=(
                "A [bold]Slurm job script[/bold] is a [bold]bash shell script[/bold] with "
                "special comments at the top that tell Slurm how to run your job.\n\n"
                "These special comments start with [code]#SBATCH[/code] and are called "
                "[bold]directives[/bold]. Slurm reads them before executing your script.\n\n"
                "The rest of the script is ordinary bash: you load modules, activate environments, "
                "and run your program."
            ),
        ),
        LessonStep(
            title="The Basic Script Skeleton",
            body=(
                "Here is the minimum structure for any Slurm job script. "
                "Every script you write will follow this pattern:"
            ),
            code="""\
#!/bin/bash
#SBATCH --job-name=my_first_job    # Name shown in the queue
#SBATCH --partition=serial          # Which partition to use
#SBATCH --time=00:30:00             # Max wall time (HH:MM:SS)
#SBATCH --mem-per-cpu=4000          # Memory per CPU in MB
#SBATCH --output=slurm-%j.out       # Output log (%j = job ID)

# ── Your commands go below ────────────────────────────────
echo "Hello from compute node: $(hostname)"
echo "Job ID: $SLURM_JOB_ID"
sleep 10
echo "Done!"
""",
            tip="Save your script with a .sh extension (e.g., hello_job.sh). You can use any text editor.",
        ),
        LessonStep(
            title="Key #SBATCH Directives Explained",
            body=(
                "Let's break down the most important directives:\n\n"
                "  [bold]--job-name[/bold]     A label for your job (shown in squeue output)\n"
                "  [bold]--partition[/bold]    Which queue to submit to\n"
                "  [bold]--time[/bold]         Maximum run time. Format: [code]DD-HH:MM:SS[/code] or [code]HH:MM:SS[/code]\n"
                "                   Job is killed if it exceeds this limit\n"
                "  [bold]--mem-per-cpu[/bold]  RAM requested per CPU core, in MB\n"
                "  [bold]--output[/bold]       Where stdout is written. [code]%j[/code] expands to the job ID\n"
                "  [bold]--error[/bold]        Where stderr is written (defaults to --output file if omitted)\n"
                "  [bold]--ntasks[/bold]       Number of MPI tasks (default: 1)\n"
                "  [bold]--cpus-per-task[/bold] CPU cores per task (for multi-threaded programs)"
            ),
        ),
        LessonStep(
            title="Requesting Email Notifications",
            body=(
                "Slurm can email you when your job starts, ends, or fails. "
                "This is very useful for long-running jobs:"
            ),
            code="""\
#SBATCH --mail-type=BEGIN,END,FAIL
#SBATCH --mail-user=your_netid@princeton.edu
""",
            tip="Set --mail-type=END,FAIL so you get an email when the job finishes or crashes, but not when it starts.",
        ),
        LessonStep(
            title="Environment Variables Inside Your Job",
            body=(
                "Slurm sets several useful environment variables that you can use inside your script:\n\n"
                "  [bold]$SLURM_JOB_ID[/bold]       — Your job's unique ID number\n"
                "  [bold]$SLURM_JOB_NAME[/bold]     — The --job-name you set\n"
                "  [bold]$SLURM_NTASKS[/bold]        — Number of tasks allocated\n"
                "  [bold]$SLURM_CPUS_PER_TASK[/bold] — CPUs per task allocated\n"
                "  [bold]$SLURMD_NODENAME[/bold]     — The compute node your job is running on\n\n"
                "These are very useful for logging and debugging."
            ),
            code='echo "Running on node: $SLURMD_NODENAME, Job ID: $SLURM_JOB_ID"',
        ),
    ],
)

_M1_L3 = Lesson(
    id="m1_l3_submit_monitor",
    title="Submitting and Monitoring Jobs",
    summary="Use sbatch, squeue, and scancel to submit, watch, and cancel jobs.",
    quiz_id="quiz_m1_l3",
    steps=[
        LessonStep(
            title="Submitting with sbatch",
            body=(
                "[code]sbatch[/code] submits your job script to the queue. "
                "Slurm responds with the job ID immediately:"
            ),
            code="""\
sbatch hello_job.sh
# Output: Submitted batch job 12345678
""",
            tip="Write down your job ID! You'll need it to check status or cancel the job.",
        ),
        LessonStep(
            title="Checking the Queue with squeue",
            body=(
                "[code]squeue[/code] shows jobs currently in the queue. "
                "By default it shows all jobs; use [code]-u[/code] to filter yours:"
            ),
            code="""\
squeue -u $USER                # Show only your jobs
squeue -u $USER --format="%i %j %t %M %l %R"  # Custom format
""",
        ),
        LessonStep(
            title="Understanding Job States",
            body=(
                "The [bold]ST[/bold] column in squeue output shows the job state:\n\n"
                "  [bold green]R[/bold green]   RUNNING    — Your job is executing on a compute node\n"
                "  [bold yellow]PD[/bold yellow]  PENDING    — Waiting in the queue for resources\n"
                "  [bold]CG[/bold]  COMPLETING — Job finished, cleanup in progress\n"
                "  [bold red]F[/bold red]   FAILED     — Job exited with a non-zero code\n"
                "  [bold]CA[/bold]  CANCELLED  — Job was manually cancelled\n"
                "  [bold]TO[/bold]  TIMEOUT    — Job exceeded the --time limit\n\n"
                "Most jobs spend time in [bold yellow]PD[/bold yellow] before starting. "
                "How long depends on cluster load and your requested resources."
            ),
            tip="If your job stays PENDING for a long time, try requesting less memory or time, or switch to the 'all' partition.",
        ),
        LessonStep(
            title="Cancelling Jobs with scancel",
            body="Use [code]scancel[/code] to cancel a queued or running job:",
            code="""\
scancel 12345678          # Cancel a specific job by ID
scancel -u $USER          # Cancel ALL your jobs (use carefully!)
scancel -n my_job_name    # Cancel all jobs with a specific name
""",
        ),
        LessonStep(
            title="Checking Cluster Resources with sinfo",
            body=(
                "[code]sinfo[/code] shows the state of partitions and nodes — "
                "useful for seeing how busy the cluster is:"
            ),
            code="""\
sinfo                      # Show all partitions
sinfo -p gpu               # Show only the gpu partition
sinfo -o "%P %a %l %D %t %N"  # Custom format
""",
        ),
    ],
)

_M1_L4 = Lesson(
    id="m1_l4_after_job",
    title="After Your Job: Logs and sacct",
    summary="Read output logs, check exit codes, and use sacct to review job history.",
    quiz_id="quiz_m1_l4",
    steps=[
        LessonStep(
            title="Reading Your Output Log",
            body=(
                "When your job finishes, Slurm writes your program's output to the log file "
                "you specified with [code]--output[/code] (default: [code]slurm-JOBID.out[/code]).\n\n"
                "View it with:"
            ),
            code="""\
cat slurm-12345678.out      # View the whole file
tail -f slurm-12345678.out  # Watch a running job's output live
""",
            tip="If you see nothing in the log, your job may have crashed before writing output. Check the error file too.",
        ),
        LessonStep(
            title="Checking Job History with sacct",
            body=(
                "[code]sacct[/code] shows completed job information including exit codes and resource usage. "
                "This is essential for debugging failed jobs:"
            ),
            code="""\
sacct -u $USER                     # All your recent jobs
sacct -j 12345678                  # Specific job by ID
sacct -j 12345678 --format=JobID,JobName,State,ExitCode,Elapsed,MaxRSS
""",
        ),
        LessonStep(
            title="Understanding Exit Codes",
            body=(
                "The [bold]ExitCode[/bold] column in sacct shows how your job ended:\n\n"
                "  [bold green]0:0[/bold green]   — Success\n"
                "  [bold red]1:0[/bold red]   — Your program exited with error code 1\n"
                "  [bold red]X:Y[/bold red]   — [code]X[/code] = program exit code, [code]Y[/code] = signal number\n\n"
                "Common non-zero codes:\n"
                "  [bold]1[/bold]   — General error (check your script and program output)\n"
                "  [bold]137[/bold] — Out of memory (OOM) — increase --mem-per-cpu\n"
                "  [bold]127[/bold] — Command not found (module not loaded?)"
            ),
            tip="ExitCode 0:0 is success. Anything else means something went wrong — read the log file carefully.",
        ),
        LessonStep(
            title="Checking Efficiency: seff",
            body=(
                "[code]seff[/code] (Slurm efficiency) gives a quick summary of how efficiently "
                "your job used the resources it requested. "
                "It helps you avoid over-requesting (which wastes your allocation and hurts your priority):"
            ),
            code="""\
seff 12345678
# Shows: CPU efficiency, memory efficiency, wall clock time vs. requested
""",
            tip="Aim for >80% CPU and memory efficiency. If you used only 10% of memory requested, lower --mem-per-cpu next time.",
        ),
    ],
)

# ─────────────────────────────────────────────────────────────────────────────
# MODULE 2: GPU Jobs on Adroit
# ─────────────────────────────────────────────────────────────────────────────

_M2_L1 = Lesson(
    id="m2_l1_gpu_overview",
    title="What is a GPU and Why Use One?",
    summary="Understand GPUs, when they help, and what hardware Adroit has.",
    quiz_id="quiz_m2_l1",
    steps=[
        LessonStep(
            title="CPU vs. GPU: A Key Difference",
            body=(
                "A [bold]CPU[/bold] (Central Processing Unit) is great at handling a few "
                "complex tasks at once — it has a small number of powerful cores (e.g. 8–64).\n\n"
                "A [bold]GPU[/bold] (Graphics Processing Unit) has [bold]thousands of simpler cores[/bold] "
                "designed to do the same operation on many data points at once — this is called "
                "[bold]data parallelism[/bold].\n\n"
                "GPUs are perfect for:\n"
                "  • Training deep learning / neural network models\n"
                "  • Running molecular dynamics simulations\n"
                "  • Image and video processing\n"
                "  • Computational fluid dynamics"
            ),
        ),
        LessonStep(
            title="GPU Hardware on Adroit",
            body=(
                "Adroit's GPU nodes have two types of NVIDIA cards:\n\n"
                "  [bold cyan]NVIDIA V100[/bold cyan]\n"
                "  • 32 GB HBM2 memory\n"
                "  • Excellent for mixed-precision training\n"
                "  • Available in the [bold]gpu[/bold] partition\n\n"
                "  [bold cyan]NVIDIA A100[/bold cyan]\n"
                "  • 40 GB HBM2e memory\n"
                "  • 3rd-generation Tensor Cores — very fast for AI workloads\n"
                "  • Available in both [bold]gpu[/bold] and [bold]mig[/bold] partitions\n\n"
                "  [bold cyan]A100 MIG slices[/bold cyan] (via mig partition)\n"
                "  • The A100 can be sliced into smaller virtual GPUs\n"
                "  • Each slice has ~5 GB or ~10 GB of memory\n"
                "  • Shorter queue wait times — great for small jobs"
            ),
            tip="If your model fits in 10 GB of GPU memory, use the 'mig' partition. Queue times are usually much shorter.",
        ),
        LessonStep(
            title="When NOT to Use a GPU",
            body=(
                "GPUs are not always faster. They help when your workload:\n\n"
                "  [bold green]✓[/bold green]  Does many identical operations in parallel (matrix math, convolutions)\n"
                "  [bold green]✓[/bold green]  Works with large batches of data\n"
                "  [bold green]✓[/bold green]  Is supported by GPU-accelerated libraries (PyTorch, TensorFlow, CUDA)\n\n"
                "GPUs do NOT help if your workload:\n\n"
                "  [bold red]✗[/bold red]  Has complex branching logic or serial dependencies\n"
                "  [bold red]✗[/bold red]  Has a small dataset that fits easily in CPU cache\n"
                "  [bold red]✗[/bold red]  Spends most time on I/O, not computation"
            ),
        ),
    ],
)

_M2_L2 = Lesson(
    id="m2_l2_gpu_script",
    title="Requesting GPUs in a Job Script",
    summary="Learn --gres, GPU partitions, and how to write a GPU job script.",
    quiz_id="quiz_m2_l2",
    steps=[
        LessonStep(
            title="Requesting a GPU with --gres",
            body=(
                "To request GPU resources, use the [code]--gres[/code] (Generic RESource) directive.\n\n"
                "The format is: [code]--gres=gpu:N[/code] where N is the number of GPUs.\n\n"
                "You must also set [code]--partition=gpu[/code] (or [code]mig[/code]) — "
                "CPU partitions have no GPUs!"
            ),
            code="""\
#SBATCH --partition=gpu
#SBATCH --gres=gpu:1
""",
            tip="Always request the minimum GPUs you need. Requesting more GPUs increases queue wait time.",
        ),
        LessonStep(
            title="Requesting a Specific GPU Type",
            body=(
                "To request a specific GPU model, use [code]--constraint[/code]:\n"
            ),
            code="""\
#SBATCH --partition=gpu
#SBATCH --gres=gpu:1
#SBATCH --constraint=v100   # Request NVIDIA V100 specifically
# or
#SBATCH --constraint=a100   # Request NVIDIA A100 specifically
""",
            tip="Omitting --constraint lets Slurm assign any available GPU, which usually means shorter wait times.",
        ),
        LessonStep(
            title="Complete GPU Job Script Example",
            body="A complete GPU job script for running a PyTorch training script:",
            code="""\
#!/bin/bash
#SBATCH --job-name=pytorch_train
#SBATCH --partition=gpu
#SBATCH --gres=gpu:1
#SBATCH --time=02:00:00
#SBATCH --mem-per-cpu=8000
#SBATCH --cpus-per-task=4
#SBATCH --output=slurm-%j.out
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=your_netid@princeton.edu

# Load CUDA and conda modules
module purge
module load anaconda3/2023.9

# Activate your conda environment
conda activate my_pytorch_env

# Run your training script
python train.py --epochs 10 --batch-size 64

echo "Job finished at: $(date)"
""",
        ),
        LessonStep(
            title="Checking GPU Allocation Inside Your Job",
            body=(
                "Once your job starts, you can verify GPU assignment with:"
            ),
            code="""\
nvidia-smi                      # Show GPU info and running processes
nvidia-smi --query-gpu=name,memory.total --format=csv  # Compact summary
echo $CUDA_VISIBLE_DEVICES       # Which GPU IDs Slurm allocated
""",
            tip="Always check that CUDA_VISIBLE_DEVICES is set and your code is actually using the GPU (not falling back to CPU).",
        ),
    ],
)

_M2_L3 = Lesson(
    id="m2_l3_cuda_setup",
    title="CUDA, Modules, and PyTorch on Adroit",
    summary="Load CUDA modules and set up PyTorch inside a Slurm job.",
    quiz_id="quiz_m2_l3",
    steps=[
        LessonStep(
            title="What is CUDA?",
            body=(
                "[bold]CUDA[/bold] (Compute Unified Device Architecture) is NVIDIA's platform "
                "for GPU programming. Deep learning frameworks like PyTorch and TensorFlow "
                "use CUDA under the hood.\n\n"
                "To use CUDA on Adroit, you load it via the [bold]module system[/bold]. "
                "The module system controls which software is available in your environment."
            ),
        ),
        LessonStep(
            title="Loading CUDA via the Module System",
            body=(
                "Use [code]module load[/code] to make CUDA available. "
                "Always [code]module purge[/code] first to start with a clean slate:"
            ),
            code="""\
module purge
module avail cudatoolkit       # See available CUDA versions
module load cudatoolkit/12.4   # Load a specific version
nvcc --version                  # Verify CUDA is loaded
""",
            tip="PyTorch wheels are pre-compiled for specific CUDA versions. Check which CUDA version your PyTorch was built for.",
        ),
        LessonStep(
            title="Verifying GPU in Python / PyTorch",
            body=(
                "Add this check at the start of your Python script to confirm the GPU is accessible:"
            ),
            code="""\
import torch
print(f"CUDA available: {torch.cuda.is_available()}")
print(f"GPU count: {torch.cuda.device_count()}")
print(f"GPU name: {torch.cuda.get_device_name(0)}")

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")
""",
            tip="If torch.cuda.is_available() returns False, your CUDA version or conda environment may be misconfigured.",
        ),
        LessonStep(
            title="Interactive GPU Session with srun",
            body=(
                "For debugging, you can request an [bold]interactive session[/bold] on a GPU node "
                "using [code]srun[/code]. This gives you a shell directly on the compute node:"
            ),
            code="""\
srun --partition=gpu --gres=gpu:1 --time=01:00:00 --mem-per-cpu=4000 --pty bash
# You are now on a GPU compute node!
# Run python, test your code, then exit when done
""",
            tip="Interactive sessions use the same resources as batch jobs. Always exit promptly when done to free up GPUs for others.",
        ),
    ],
)

# ─────────────────────────────────────────────────────────────────────────────
# MODULE 3: Python and Conda on Adroit
# ─────────────────────────────────────────────────────────────────────────────

_M3_L1 = Lesson(
    id="m3_l1_module_system",
    title="The Module System on Adroit",
    summary="Learn to use 'module load', 'module avail', and 'module purge'.",
    quiz_id="quiz_m3_l1",
    steps=[
        LessonStep(
            title="Why a Module System?",
            body=(
                "A cluster like Adroit hosts [bold]hundreds of users[/bold] with different software "
                "needs. Some need Python 3.9, others Python 3.11. Some need GCC 9, others GCC 12.\n\n"
                "The [bold]Lmod module system[/bold] solves this by letting each user "
                "dynamically load only the software they need, without conflicting with others."
            ),
        ),
        LessonStep(
            title="Discovering Available Software",
            body=(
                "Use [code]module avail[/code] to see what is installed on Adroit:"
            ),
            code="""\
module avail                  # List ALL available modules
module avail python           # Filter by name
module avail anaconda          # Find conda distributions
module spider pytorch         # Search for a specific package
""",
        ),
        LessonStep(
            title="Loading and Unloading Modules",
            body=(
                "Load modules before using their software. Unload when done:"
            ),
            code="""\
module load anaconda3/2023.9   # Load a specific version of Anaconda
module load cudatoolkit/12.4   # Load CUDA
module list                    # See currently loaded modules
module unload anaconda3        # Remove a specific module
module purge                   # Remove ALL loaded modules
""",
            tip="Always add 'module purge' at the top of your job scripts! Without it, modules from your login session may bleed into the job.",
        ),
        LessonStep(
            title="Modules in Job Scripts",
            body=(
                "The module system must be explicitly initialized in job scripts. "
                "Here is the safe pattern:"
            ),
            code="""\
#!/bin/bash
#SBATCH ...

# Safe module setup — always do this first
module purge
module load anaconda3/2023.9

# Now use the software
python --version
""",
        ),
    ],
)

_M3_L2 = Lesson(
    id="m3_l2_conda_envs",
    title="Conda Environments on Adroit",
    summary="Create and manage conda environments, and activate them inside jobs.",
    quiz_id="quiz_m3_l2",
    steps=[
        LessonStep(
            title="What is a Conda Environment?",
            body=(
                "A [bold]conda environment[/bold] is an isolated Python installation with its "
                "own packages and dependencies. This means:\n\n"
                "  • You can have multiple projects with conflicting dependencies\n"
                "  • Upgrading one project's packages won't break another\n"
                "  • Your environment is reproducible and shareable\n\n"
                "On Adroit, you create conda environments in your home directory, "
                "then activate them in your job scripts."
            ),
        ),
        LessonStep(
            title="Creating a Conda Environment",
            body=(
                "Run these commands on the [bold]login node[/bold] (before submitting any jobs) "
                "to create your environment:"
            ),
            code="""\
# First, load Anaconda
module load anaconda3/2023.9

# Create a new environment named 'myenv' with Python 3.11
conda create -n myenv python=3.11 -y

# Activate the environment
conda activate myenv

# Install packages
conda install numpy pandas scikit-learn -y
pip install some-package         # pip also works inside conda envs
""",
            tip="Create environments on the login node, not inside job scripts. Environment creation can take minutes and is I/O heavy.",
        ),
        LessonStep(
            title="Activating a Conda Environment in a Job Script",
            body=(
                "Inside a job script, use [code]conda activate[/code] "
                "after loading Anaconda:"
            ),
            code="""\
#!/bin/bash
#SBATCH --job-name=python_job
#SBATCH --partition=serial
#SBATCH --time=01:00:00
#SBATCH --mem-per-cpu=4000
#SBATCH --output=slurm-%j.out

module purge
module load anaconda3/2023.9
conda activate myenv

python my_script.py
""",
        ),
        LessonStep(
            title="Listing and Removing Environments",
            body="Useful commands for managing your conda environments:",
            code="""\
conda env list                    # List all your environments
conda deactivate                  # Deactivate the current environment
conda env remove -n myenv         # Delete an environment
conda env export > environment.yml # Export env for reproducibility
conda env create -f environment.yml # Recreate from exported file
""",
            tip="Store your environment.yml in your project repo — it lets anyone reproduce your exact software stack.",
        ),
    ],
)

_M3_L3 = Lesson(
    id="m3_l3_python_job",
    title="End-to-End Python Job on Adroit",
    summary="Put it all together: conda env + Python script + Slurm batch script.",
    quiz_id="quiz_m3_l3",
    steps=[
        LessonStep(
            title="The Complete Workflow",
            body=(
                "Running a Python job on Adroit involves these steps:\n\n"
                "  [bold]1.[/bold] SSH into Adroit and create your conda environment\n"
                "  [bold]2.[/bold] Copy or write your Python script on Adroit\n"
                "  [bold]3.[/bold] Write a Slurm batch script that activates the env and runs the script\n"
                "  [bold]4.[/bold] Submit the job with [code]sbatch[/code]\n"
                "  [bold]5.[/bold] Monitor with [code]squeue[/code] and review logs when done"
            ),
        ),
        LessonStep(
            title="Example: The Python Script",
            body="Here is a simple example Python script ([bold]analysis.py[/bold]):",
            code="""\
# analysis.py
import numpy as np
import sys

print(f"Python: {sys.version}")
print(f"NumPy: {np.__version__}")

data = np.random.randn(1000, 1000)
result = np.linalg.eigvals(data)
print(f"Computed {len(result)} eigenvalues")
print(f"Mean eigenvalue magnitude: {np.abs(result).mean():.4f}")
""",
        ),
        LessonStep(
            title="Example: The Slurm Batch Script",
            body="The corresponding Slurm script ([bold]run_analysis.sh[/bold]):",
            code="""\
#!/bin/bash
#SBATCH --job-name=numpy_analysis
#SBATCH --partition=serial
#SBATCH --time=00:30:00
#SBATCH --mem-per-cpu=8000
#SBATCH --cpus-per-task=1
#SBATCH --output=analysis-%j.out
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=your_netid@princeton.edu

echo "Job started at: $(date)"
echo "Running on node: $SLURMD_NODENAME"

module purge
module load anaconda3/2023.9
conda activate myenv

cd $SLURM_SUBMIT_DIR    # Change to the directory where you ran sbatch

python analysis.py

echo "Job finished at: $(date)"
""",
            tip="Use $SLURM_SUBMIT_DIR to make sure your job runs in the directory where you submitted it, not your home directory.",
        ),
        LessonStep(
            title="Submitting and Checking Results",
            body="Submit and monitor your job:",
            code="""\
# Submit
sbatch run_analysis.sh
# Output: Submitted batch job 12345678

# Monitor
squeue -u $USER

# View output when done
cat analysis-12345678.out

# Check efficiency
seff 12345678
""",
        ),
    ],
)

# ─────────────────────────────────────────────────────────────────────────────
# MODULE 4: MPI and Parallel Jobs
# ─────────────────────────────────────────────────────────────────────────────

_M4_L1 = Lesson(
    id="m4_l1_parallelism",
    title="Parallelism Concepts",
    summary="Understand serial, multi-core, and multi-node parallelism.",
    quiz_id="quiz_m4_l1",
    steps=[
        LessonStep(
            title="Serial vs. Parallel Computing",
            body=(
                "[bold]Serial (sequential)[/bold] computing:\n"
                "  • One task runs at a time, in order\n"
                "  • Simple to write and debug\n"
                "  • Limited by a single CPU core's speed\n\n"
                "[bold]Parallel computing[/bold]:\n"
                "  • Multiple tasks run simultaneously on multiple cores or nodes\n"
                "  • Can dramatically speed up computation\n"
                "  • Requires careful design (not all problems parallelize well)"
            ),
        ),
        LessonStep(
            title="Shared Memory: Multi-Core (OpenMP / threading)",
            body=(
                "[bold]Shared memory[/bold] parallelism uses multiple cores [bold]on the same node[/bold], "
                "all accessing the same RAM.\n\n"
                "  • Tools: OpenMP, Python's [code]multiprocessing[/code], threading\n"
                "  • In Slurm: use [code]--cpus-per-task=N[/code] on a single node\n"
                "  • Easier to set up than MPI\n"
                "  • Limited to the cores available on one node (up to ~96 on Adroit)"
            ),
            code="""\
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8   # Use 8 cores on 1 node
""",
        ),
        LessonStep(
            title="Distributed Memory: Multi-Node (MPI)",
            body=(
                "[bold]Distributed memory[/bold] parallelism spans [bold]multiple nodes[/bold], "
                "each with its own RAM. Processes communicate by passing messages.\n\n"
                "  • Tool: [bold]MPI[/bold] (Message Passing Interface)\n"
                "  • In Slurm: use [code]--nodes[/code] and [code]--ntasks-per-node[/code]\n"
                "  • Required for very large jobs that don't fit on one node\n"
                "  • More complex: you must design how processes communicate"
            ),
            code="""\
#SBATCH --nodes=4
#SBATCH --ntasks-per-node=16   # 4 nodes × 16 tasks = 64 MPI ranks total
""",
        ),
        LessonStep(
            title="Choosing the Right Approach",
            body=(
                "A quick guide to picking your parallelism strategy:\n\n"
                "  Need < 96 cores → [bold]Multi-core on 1 node[/bold] (--cpus-per-task)\n"
                "  Need > 1 node, data fits in memory → [bold]MPI across nodes[/bold]\n"
                "  Matrix/DL operations → [bold]GPU[/bold] (see Module 2)\n"
                "  Many independent runs → [bold]Job arrays[/bold] (--array=1-100)\n\n"
                "Always start with the simplest approach and scale up only if needed."
            ),
            tip="Amdahl's Law: if only 90% of your code can be parallelized, you can never achieve more than 10x speedup no matter how many cores you add.",
        ),
    ],
)

_M4_L2 = Lesson(
    id="m4_l2_mpi_scripts",
    title="MPI Job Scripts on Adroit",
    summary="Write Slurm scripts for MPI jobs using srun and mpirun.",
    quiz_id="quiz_m4_l2",
    steps=[
        LessonStep(
            title="What is MPI?",
            body=(
                "[bold]MPI[/bold] (Message Passing Interface) is the standard way to write "
                "programs that run across multiple nodes simultaneously.\n\n"
                "  • Your program starts N copies (called [bold]ranks[/bold]) simultaneously\n"
                "  • Each rank has its own memory and CPU\n"
                "  • Ranks communicate by sending and receiving [bold]messages[/bold]\n\n"
                "Adroit supports [bold]OpenMPI[/bold] and [bold]MPICH[/bold] implementations."
            ),
        ),
        LessonStep(
            title="Loading MPI Modules",
            body="Load an MPI module on the login node to compile or inspect available versions:",
            code="""\
module avail openmpi             # See available OpenMPI versions
module load openmpi/gcc/4.1.2    # Load a specific version
mpirun --version                 # Verify
""",
        ),
        LessonStep(
            title="MPI Job Script with srun",
            body=(
                "On Slurm clusters, [code]srun[/code] is the preferred way to launch MPI jobs "
                "(it integrates tightly with Slurm's resource allocation):"
            ),
            code="""\
#!/bin/bash
#SBATCH --job-name=mpi_job
#SBATCH --partition=serial
#SBATCH --nodes=2
#SBATCH --ntasks-per-node=16    # 2 × 16 = 32 MPI ranks total
#SBATCH --cpus-per-task=1
#SBATCH --time=02:00:00
#SBATCH --mem-per-cpu=4000
#SBATCH --output=mpi-%j.out

module purge
module load openmpi/gcc/4.1.2

echo "Total tasks: $SLURM_NTASKS"
echo "Nodes: $SLURM_NNODES"

srun ./my_mpi_program
""",
        ),
        LessonStep(
            title="Hybrid MPI + OpenMP",
            body=(
                "For maximum performance, many codes use both MPI (between nodes) "
                "and OpenMP threads (within a node):"
            ),
            code="""\
#!/bin/bash
#SBATCH --nodes=4
#SBATCH --ntasks-per-node=4    # 4 MPI ranks per node
#SBATCH --cpus-per-task=8      # Each rank uses 8 OpenMP threads
#SBATCH --time=04:00:00
#SBATCH --mem-per-cpu=4000

module purge
module load openmpi/gcc/4.1.2

export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK

srun ./my_hybrid_program
""",
            tip="Total CPUs = nodes × ntasks-per-node × cpus-per-task. Make sure this matches your node's core count.",
        ),
    ],
)

_M4_L3 = Lesson(
    id="m4_l3_mpi_example",
    title="A Working MPI Example with mpi4py",
    summary="Write and run a real MPI Python program using mpi4py on Adroit.",
    quiz_id="quiz_m4_l3",
    steps=[
        LessonStep(
            title="What is mpi4py?",
            body=(
                "[bold]mpi4py[/bold] is a Python library that provides MPI bindings. "
                "It lets you write MPI programs in Python with a Pythonic API.\n\n"
                "Install it in your conda environment:\n"
            ),
            code="""\
module load anaconda3/2023.9
conda activate myenv
conda install -c conda-forge mpi4py
""",
        ),
        LessonStep(
            title="Example: Hello World with mpi4py",
            body="Save this as [bold]hello_mpi.py[/bold]:",
            code="""\
# hello_mpi.py
from mpi4py import MPI

comm = MPI.COMM_WORLD          # The global communicator
rank = comm.Get_rank()          # My rank (0 to N-1)
size = comm.Get_size()          # Total number of ranks

print(f"Hello from rank {rank} of {size}")

# Gather all ranks' messages to rank 0
message = f"Greetings from rank {rank}"
all_messages = comm.gather(message, root=0)

if rank == 0:
    print("\\nAll messages received by rank 0:")
    for msg in all_messages:
        print(f"  {msg}")
""",
        ),
        LessonStep(
            title="Slurm Script for the mpi4py Example",
            body="Save this as [bold]run_hello_mpi.sh[/bold]:",
            code="""\
#!/bin/bash
#SBATCH --job-name=mpi4py_hello
#SBATCH --partition=serial
#SBATCH --nodes=2
#SBATCH --ntasks-per-node=4    # 8 MPI ranks total
#SBATCH --time=00:10:00
#SBATCH --mem-per-cpu=2000
#SBATCH --output=hello_mpi-%j.out

module purge
module load anaconda3/2023.9
module load openmpi/gcc/4.1.2

conda activate myenv

srun python hello_mpi.py
""",
        ),
        LessonStep(
            title="Expected Output and Troubleshooting",
            body=(
                "After running [code]sbatch run_hello_mpi.sh[/code], you should see output like:\n"
            ),
            code="""\
Hello from rank 3 of 8
Hello from rank 0 of 8
Hello from rank 5 of 8
...

All messages received by rank 0:
  Greetings from rank 0
  Greetings from rank 1
  ...
""",
            tip=(
                "If you get 'ImportError: mpi4py', your conda env may not have mpi4py installed, "
                "or you loaded a different MPI module than what mpi4py was compiled against. "
                "Use 'conda install -c conda-forge mpi4py' to get a version that auto-detects MPI."
            ),
        ),
    ],
)

# ─────────────────────────────────────────────────────────────────────────────
# Assemble all modules
# ─────────────────────────────────────────────────────────────────────────────

MODULES: list[Module] = [
    Module(
        id="slurm_basics",
        title="Module 1: Basic Slurm Commands",
        description="Learn what HPC is, how Slurm works, and the core commands for submitting and monitoring jobs.",
        lessons=[_M1_L1, _M1_L2, _M1_L3, _M1_L4],
    ),
    Module(
        id="gpu_jobs",
        title="Module 2: GPU Jobs on Adroit",
        description="Understand GPU hardware on Adroit, request GPUs in job scripts, and set up CUDA and PyTorch.",
        lessons=[_M2_L1, _M2_L2, _M2_L3],
    ),
    Module(
        id="python_conda",
        title="Module 3: Python and Conda on Adroit",
        description="Master the module system, create conda environments, and run end-to-end Python jobs.",
        lessons=[_M3_L1, _M3_L2, _M3_L3],
    ),
    Module(
        id="mpi_parallel",
        title="Module 4: MPI and Parallel Jobs",
        description="Learn parallelism concepts, write MPI job scripts, and run a real mpi4py example.",
        lessons=[_M4_L1, _M4_L2, _M4_L3],
    ),
]
