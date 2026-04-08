# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [0.1.0] - 2026-04-08

### Added
- Initial release of the Slurm + Princeton Adroit interactive CLI learning tool
- 4 guided modules with 13 step-by-step lessons for complete beginners
  - Module 1: Basic Slurm Commands (sbatch, squeue, scancel, sacct, seff)
  - Module 2: GPU Jobs on Adroit (--gres, CUDA, PyTorch, interactive sessions)
  - Module 3: Python and Conda on Adroit (module system, conda environments)
  - Module 4: MPI and Parallel Jobs (parallelism concepts, srun, mpi4py)
- 13 quizzes with explanations, one per lesson
- Interactive script generator wizard for 5 job types:
  - Serial CPU job
  - GPU job
  - MPI parallel job
  - Python / Conda job
  - Hybrid GPU + Conda job
- Slurm command reference card with 8 sections and ~50 entries
- Adroit Tips panel with Princeton-specific guidance (partitions, storage, etiquette)
- Progress tracking persisted to `~/.slurm_tutor_progress.json`
- `--no-color` flag for terminals without color support
- Installable as `slurm-tutor` CLI command via `pip install -e .`
