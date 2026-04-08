# Slurm + Princeton Adroit — Interactive Learning Tool

An interactive CLI tutor for learning Slurm and submitting jobs to Princeton's Adroit HPC cluster. No HPC account needed to use the tutor.

## Features

- **4 guided modules** with 13 step-by-step lessons (beginner-friendly)
- **Interactive script generator** — answer a few questions, get a ready-to-submit `.sh` file
- **Quizzes** after each lesson to test your understanding
- **Command reference card** for all key Slurm commands and `#SBATCH` directives
- **Adroit Tips** — Princeton-specific guidance, partition details, and common gotchas
- Progress saved automatically between sessions

## Modules

| Module | Topics |
|---|---|
| 1. Basic Slurm Commands | What is HPC/Adroit, writing job scripts, sbatch/squeue/scancel, sacct |
| 2. GPU Jobs on Adroit | GPU hardware, --gres, CUDA setup, PyTorch, interactive sessions |
| 3. Python & Conda | Module system, conda environments, end-to-end Python job |
| 4. MPI & Parallel Jobs | Parallelism concepts, MPI scripts, mpi4py example |

## Quick Start

```bash
# Install dependencies
pip install rich questionary

# Run the tutor
python main.py
```

Or install as a command:

```bash
pip install -e .
slurm-tutor
```

## Requirements

- Python 3.10+
- `rich >= 13.0`
- `questionary >= 2.0`
