"""Command-line interface."""
import argparse
import curses

from . import __version__, config
from .app import run


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        prog="snake",
        description="Play Snake in your terminal.",
    )
    parser.add_argument(
        "-d",
        "--difficulty",
        choices=list(config.DIFFICULTIES),
        default="normal",
        help="how fast the snake moves (default: %(default)s)",
    )
    parser.add_argument(
        "--wrap",
        action="store_true",
        help="let the snake go through the walls",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    curses.wrapper(run, config.DIFFICULTIES[args.difficulty], args.wrap)
