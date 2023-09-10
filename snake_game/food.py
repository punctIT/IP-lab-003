"""Placing food on free cells of the board."""
import random
from typing import Iterable, List, Optional

from .snake import Point


def free_cells(height: int, width: int, occupied: Iterable[Point]) -> List[Point]:
    """All cells inside the border that are not in ``occupied``."""
    taken = set(occupied)
    return [
        (y, x)
        for y in range(1, height - 1)
        for x in range(1, width - 1)
        if (y, x) not in taken
    ]


def spawn_food(
    height: int, width: int, occupied: Iterable[Point], rng=random
) -> Optional[Point]:
    """Pick a random free cell for the next piece of food.

    Returns None when there is no free cell left, i.e. the snake fills
    the whole board.
    """
    cells = free_cells(height, width, occupied)
    if not cells:
        return None
    return rng.choice(cells)
