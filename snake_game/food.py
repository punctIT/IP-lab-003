"""Placing food on the board."""
from .utils import random_cell


def spawn_food(height, width):
    return random_cell(height, width)
