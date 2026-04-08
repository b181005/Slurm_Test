"""Quiz questions linked to lesson IDs."""
from dataclasses import dataclass, field


@dataclass
class QuizQuestion:
    question: str
    choices: list[str]
    correct_index: int
    explanation: str


@dataclass
class Quiz:
    id: str
    title: str
    questions: list[QuizQuestion] = field(default_factory=list)


QUIZZES: dict[str, Quiz] = {
    "quiz_m1_l1": Quiz(
        id="quiz_m1_l1",
        title="What is HPC and Adroit?",
        questions=[
            QuizQuestion(
                question="What is the login node used for on Adroit?",
                choices=[
                    "Running heavy compute jobs and simulations",
                    "Editing files, submitting jobs, and checking results",
                    "Storing large datasets permanently",
                    "Training machine learning models",
                ],
                correct_index=1,
                explanation=(
                    "The login node (adroit.princeton.edu) is a shared machine used for "
                    "file editing, job submission, and monitoring. Never run heavy computations "
                    "there — it is shared by all users and jobs will be killed."
                ),
            ),
            QuizQuestion(
                question="Which Adroit partition would you use for a small GPU job that needs fast queue access?",
                choices=["serial", "gpu", "mig", "class"],
                correct_index=2,
                explanation=(
                    "The 'mig' partition provides MIG-sliced A100 GPUs (~5–10 GB each). "
                    "Because jobs are smaller, the queue moves faster than the full 'gpu' partition."
                ),
            ),
            QuizQuestion(
                question="What does Slurm do?",
                choices=[
                    "Provides file storage for HPC clusters",
                    "Manages network connections between nodes",
                    "Schedules and manages compute jobs on a cluster",
                    "Monitors GPU temperatures",
                ],
                correct_index=2,
                explanation=(
                    "Slurm (Simple Linux Utility for Resource Management) is a job scheduler. "
                    "It accepts job submissions, queues them, allocates resources, and runs them "
                    "when nodes become available."
                ),
            ),
        ],
    ),
    "quiz_m1_l2": Quiz(
        id="quiz_m1_l2",
        title="Writing Your First Job Script",
        questions=[
            QuizQuestion(
                question="What does the %j placeholder in '--output=slurm-%j.out' expand to?",
                choices=[
                    "Your username",
                    "The job name",
                    "The job ID number",
                    "The current date",
                ],
                correct_index=2,
                explanation=(
                    "%j is a Slurm filename pattern that expands to the job's numeric ID. "
                    "So if your job ID is 12345, the output file will be slurm-12345.out."
                ),
            ),
            QuizQuestion(
                question="What does '#SBATCH --mem-per-cpu=4000' specify?",
                choices=[
                    "4000 MB of total memory for the whole job",
                    "4000 MB of memory per CPU core",
                    "4000 KB of swap space",
                    "4 GB of GPU memory",
                ],
                correct_index=1,
                explanation=(
                    "--mem-per-cpu specifies memory per CPU core in MB. "
                    "If you request 4 CPUs with --mem-per-cpu=4000, the total job memory is 16,000 MB (16 GB)."
                ),
            ),
            QuizQuestion(
                question="What environment variable holds your job's unique ID number inside a running job?",
                choices=[
                    "$JOB_ID",
                    "$SLURM_JOB_ID",
                    "$SLURM_JOBNAME",
                    "$PBS_JOBID",
                ],
                correct_index=1,
                explanation=(
                    "$SLURM_JOB_ID is set by Slurm when your job starts. "
                    "It contains the unique numeric job ID that you can also see in squeue and sacct."
                ),
            ),
        ],
    ),
    "quiz_m1_l3": Quiz(
        id="quiz_m1_l3",
        title="Submitting and Monitoring Jobs",
        questions=[
            QuizQuestion(
                question="What does job state 'PD' mean in squeue output?",
                choices=["Processing Done", "Pending (waiting for resources)", "Paused", "Post-processing"],
                correct_index=1,
                explanation=(
                    "PD stands for PENDING. The job is in the queue waiting for resources to become available. "
                    "This is normal — most jobs spend some time in PD before running."
                ),
            ),
            QuizQuestion(
                question="Which command cancels job 99887766?",
                choices=[
                    "squeue --cancel 99887766",
                    "scancel 99887766",
                    "sbatch --cancel 99887766",
                    "skill 99887766",
                ],
                correct_index=1,
                explanation=(
                    "scancel is the command to cancel Slurm jobs. "
                    "You provide the job ID: 'scancel 99887766'. "
                    "You can also cancel all your jobs with 'scancel -u $USER'."
                ),
            ),
            QuizQuestion(
                question="Which command shows only YOUR jobs in the queue?",
                choices=[
                    "squeue --me",
                    "squeue -u $USER",
                    "squeue --mine",
                    "squeue -j $SLURM_JOB_ID",
                ],
                correct_index=1,
                explanation=(
                    "'squeue -u $USER' filters the queue to show only jobs belonging to your username. "
                    "Without -u, squeue shows all users' jobs."
                ),
            ),
        ],
    ),
    "quiz_m1_l4": Quiz(
        id="quiz_m1_l4",
        title="After Your Job",
        questions=[
            QuizQuestion(
                question="A job finished with ExitCode '137:0'. What likely happened?",
                choices=[
                    "The job completed successfully",
                    "The job was cancelled by the user",
                    "The job ran out of memory (OOM killed)",
                    "The job timed out",
                ],
                correct_index=2,
                explanation=(
                    "Exit code 137 typically means the process was killed by the OS with SIGKILL (signal 9), "
                    "which is commonly caused by exceeding the memory limit. "
                    "Increase --mem-per-cpu and resubmit."
                ),
            ),
            QuizQuestion(
                question="Which command shows completed job resource usage and exit codes?",
                choices=["squeue", "sinfo", "sacct", "sbatch --status"],
                correct_index=2,
                explanation=(
                    "sacct (Slurm accounting) shows historical job information including state, "
                    "exit code, elapsed time, and memory used. "
                    "Use 'sacct -j JOBID --format=JobID,State,ExitCode,MaxRSS,Elapsed' for details."
                ),
            ),
        ],
    ),
    "quiz_m2_l1": Quiz(
        id="quiz_m2_l1",
        title="What is a GPU and Why Use One?",
        questions=[
            QuizQuestion(
                question="What makes GPUs better than CPUs for deep learning?",
                choices=[
                    "GPUs have faster clock speeds than CPUs",
                    "GPUs have thousands of simpler cores for data-parallel operations",
                    "GPUs have more RAM than CPUs",
                    "GPUs run Python faster than CPUs",
                ],
                correct_index=1,
                explanation=(
                    "GPUs excel at data parallelism — doing the same operation on many data points simultaneously. "
                    "Deep learning workloads (matrix multiplications, convolutions) map perfectly to this. "
                    "A GPU may have 6,000+ cores vs. a CPU's 8–64."
                ),
            ),
            QuizQuestion(
                question="Which Adroit partition should you use for a small GPU job with a model under 10 GB?",
                choices=["serial", "gpu", "mig", "all"],
                correct_index=2,
                explanation=(
                    "The 'mig' partition provides MIG-sliced A100 GPUs with ~5–10 GB memory each. "
                    "For small models, this is faster to queue and still provides strong GPU performance."
                ),
            ),
        ],
    ),
    "quiz_m2_l2": Quiz(
        id="quiz_m2_l2",
        title="Requesting GPUs in a Job Script",
        questions=[
            QuizQuestion(
                question="Which directive requests 1 GPU from Slurm?",
                choices=[
                    "#SBATCH --gpu=1",
                    "#SBATCH --gres=gpu:1",
                    "#SBATCH --resource=gpu:1",
                    "#SBATCH --gpus-per-node=1",
                ],
                correct_index=1,
                explanation=(
                    "--gres (Generic RESource) is how Slurm requests GPUs and other special hardware. "
                    "The format is --gres=gpu:N where N is the number of GPUs."
                ),
            ),
            QuizQuestion(
                question="What environment variable does Slurm set to tell your job which GPU IDs it has access to?",
                choices=[
                    "$GPU_ID",
                    "$SLURM_GPU_ID",
                    "$CUDA_VISIBLE_DEVICES",
                    "$NVIDIA_GPU_ID",
                ],
                correct_index=2,
                explanation=(
                    "Slurm sets $CUDA_VISIBLE_DEVICES to the GPU IDs allocated to your job. "
                    "CUDA-aware frameworks (PyTorch, TensorFlow) automatically respect this variable, "
                    "preventing your job from accidentally using GPUs allocated to other users."
                ),
            ),
        ],
    ),
    "quiz_m2_l3": Quiz(
        id="quiz_m2_l3",
        title="CUDA, Modules, and PyTorch on Adroit",
        questions=[
            QuizQuestion(
                question="What does 'module purge' do?",
                choices=[
                    "Deletes all your conda environments",
                    "Removes all currently loaded software modules",
                    "Clears your job output files",
                    "Resets your shell to default settings",
                ],
                correct_index=1,
                explanation=(
                    "'module purge' unloads all currently loaded modules, giving you a clean environment. "
                    "Always use it at the start of job scripts to avoid inheriting unexpected modules "
                    "from your login session."
                ),
            ),
            QuizQuestion(
                question="Which command requests an interactive GPU session for debugging?",
                choices=[
                    "sbatch --interactive --gres=gpu:1",
                    "srun --partition=gpu --gres=gpu:1 --pty bash",
                    "ssh gpu-node-01",
                    "sinteractive --gpu=1",
                ],
                correct_index=1,
                explanation=(
                    "'srun ... --pty bash' starts an interactive shell on a compute node via Slurm. "
                    "This is the correct way to get interactive access to a GPU node — "
                    "never SSH directly into compute nodes."
                ),
            ),
        ],
    ),
    "quiz_m3_l1": Quiz(
        id="quiz_m3_l1",
        title="The Module System on Adroit",
        questions=[
            QuizQuestion(
                question="Which command shows all software modules available on Adroit?",
                choices=["module list", "module show", "module avail", "module search"],
                correct_index=2,
                explanation=(
                    "'module avail' lists all modules installed on the cluster. "
                    "'module list' shows only your currently loaded modules. "
                    "You can filter with 'module avail python' to find Python-related modules."
                ),
            ),
            QuizQuestion(
                question="Why should you always include 'module purge' at the start of a job script?",
                choices=[
                    "It speeds up the module loading process",
                    "It prevents modules loaded in your login session from affecting your job",
                    "It is required by Slurm to run job scripts",
                    "It frees up memory for your job",
                ],
                correct_index=1,
                explanation=(
                    "When you log in to Adroit, you may have loaded modules in your shell. "
                    "These can persist into job scripts and cause unexpected behavior. "
                    "'module purge' ensures a clean, reproducible environment for every job."
                ),
            ),
        ],
    ),
    "quiz_m3_l2": Quiz(
        id="quiz_m3_l2",
        title="Conda Environments on Adroit",
        questions=[
            QuizQuestion(
                question="Where should you create conda environments on Adroit?",
                choices=[
                    "Inside your job script (to get fresh environments each time)",
                    "On the login node before submitting any jobs",
                    "Directly on the compute node via ssh",
                    "In /scratch/gpfs for performance",
                ],
                correct_index=1,
                explanation=(
                    "Create conda environments on the login node, not inside job scripts. "
                    "Environment creation involves downloading packages and can take many minutes. "
                    "Job scripts should only activate an already-existing environment."
                ),
            ),
            QuizQuestion(
                question="Which command exports a conda environment so others can recreate it?",
                choices=[
                    "conda env save > environment.yml",
                    "conda export > environment.yml",
                    "conda env export > environment.yml",
                    "conda package > environment.yml",
                ],
                correct_index=2,
                explanation=(
                    "'conda env export > environment.yml' writes your environment's full package list "
                    "to a YAML file. Anyone can recreate it with 'conda env create -f environment.yml'. "
                    "This is best practice for reproducible research."
                ),
            ),
        ],
    ),
    "quiz_m3_l3": Quiz(
        id="quiz_m3_l3",
        title="End-to-End Python Job on Adroit",
        questions=[
            QuizQuestion(
                question="What does $SLURM_SUBMIT_DIR contain?",
                choices=[
                    "The compute node's home directory",
                    "The path to your Slurm job script",
                    "The directory from which you ran sbatch",
                    "Your scratch storage path",
                ],
                correct_index=2,
                explanation=(
                    "$SLURM_SUBMIT_DIR is set by Slurm to the directory where you ran 'sbatch'. "
                    "Using 'cd $SLURM_SUBMIT_DIR' in your job script ensures your job runs in "
                    "the correct directory and can find your input files."
                ),
            ),
        ],
    ),
    "quiz_m4_l1": Quiz(
        id="quiz_m4_l1",
        title="Parallelism Concepts",
        questions=[
            QuizQuestion(
                question="Which Slurm directive requests multiple CPU cores on a SINGLE node?",
                choices=[
                    "#SBATCH --nodes=8",
                    "#SBATCH --ntasks=8",
                    "#SBATCH --cpus-per-task=8",
                    "#SBATCH --cores=8",
                ],
                correct_index=2,
                explanation=(
                    "--cpus-per-task requests multiple CPU cores for a single task on the same node (shared memory). "
                    "--ntasks requests multiple tasks (MPI ranks) that can span multiple nodes. "
                    "For OpenMP / threaded programs, use --cpus-per-task."
                ),
            ),
            QuizQuestion(
                question="What is Amdahl's Law about?",
                choices=[
                    "The maximum energy efficiency of parallel computations",
                    "The limit on speedup due to the serial portion of a program",
                    "How to distribute memory across MPI ranks",
                    "The relationship between node count and job cost",
                ],
                correct_index=1,
                explanation=(
                    "Amdahl's Law states that the speedup from parallelization is limited by the "
                    "fraction of the program that must remain serial. If 10% is serial, "
                    "maximum speedup is 10x, regardless of how many cores you use."
                ),
            ),
        ],
    ),
    "quiz_m4_l2": Quiz(
        id="quiz_m4_l2",
        title="MPI Job Scripts on Adroit",
        questions=[
            QuizQuestion(
                question="In a Slurm MPI job with --nodes=4 --ntasks-per-node=8, how many MPI ranks total?",
                choices=["4", "8", "12", "32"],
                correct_index=3,
                explanation=(
                    "Total MPI ranks = nodes × ntasks-per-node = 4 × 8 = 32. "
                    "Each rank is an independent process with its own memory."
                ),
            ),
            QuizQuestion(
                question="Which command is preferred for launching MPI programs on Slurm clusters?",
                choices=["mpiexec", "mpirun", "srun", "orterun"],
                correct_index=2,
                explanation=(
                    "'srun' is the Slurm-native launcher and integrates tightly with Slurm's "
                    "resource management. It automatically uses the correct number of tasks "
                    "and node layout. 'mpirun' works too but needs extra configuration."
                ),
            ),
        ],
    ),
    "quiz_m4_l3": Quiz(
        id="quiz_m4_l3",
        title="A Working MPI Example with mpi4py",
        questions=[
            QuizQuestion(
                question="In mpi4py, what does comm.Get_rank() return?",
                choices=[
                    "The total number of MPI processes",
                    "The current process's rank (0 to N-1)",
                    "The current node's hostname",
                    "The job ID",
                ],
                correct_index=1,
                explanation=(
                    "comm.Get_rank() returns the rank of the current process, numbered 0 to N-1, "
                    "where N is the total number of MPI processes (comm.Get_size()). "
                    "Rank 0 is conventionally the 'root' process."
                ),
            ),
        ],
    ),
}
