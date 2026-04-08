import argparse
import sys

from slurm_tutor.app import App


def parse_args():
    parser = argparse.ArgumentParser(
        prog="slurm-tutor",
        description="Interactive CLI learning tool for Slurm and Princeton Adroit HPC",
    )
    parser.add_argument(
        "--no-color", action="store_true", help="Disable colored output"
    )
    parser.add_argument(
        "--version", action="version", version="slurm-tutor 0.1.0"
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    try:
        App(no_color=args.no_color).run()
    except KeyboardInterrupt:
        print("\nGoodbye!")
        sys.exit(0)
