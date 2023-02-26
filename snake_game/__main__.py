"""Allow running the game with ``python -m snake_game``."""
import curses

from .game import run

curses.wrapper(run)
