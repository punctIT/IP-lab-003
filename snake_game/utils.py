"""Small helpers shared by the game modules."""
import random


def add(a, b):
    """Add two (y, x) pairs."""
    return (a[0] + b[0], a[1] + b[1])


def random_cell(height, width):
    """Return a random (y, x) cell inside a bordered area."""
    return (random.randint(1, height - 2), random.randint(1, width - 2))
