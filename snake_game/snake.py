"""The snake: its body, direction and growth."""
from typing import List, Tuple

Point = Tuple[int, int]

UP: Point = (-1, 0)
DOWN: Point = (1, 0)
LEFT: Point = (0, -1)
RIGHT: Point = (0, 1)


def add(a: Point, b: Point) -> Point:
    """Add two (y, x) pairs."""
    return (a[0] + b[0], a[1] + b[1])


class Snake:
    def __init__(self, head: Point, length: int = 3, direction: Point = RIGHT) -> None:
        self.direction = direction
        # build the body behind the head, opposite to the direction
        self.body: List[Point] = [
            (head[0] - direction[0] * i, head[1] - direction[1] * i)
            for i in range(length)
        ]
        self._pending_growth = 0

    @property
    def head(self) -> Point:
        return self.body[0]

    def turn(self, direction: Point) -> None:
        """Change direction, ignoring a turn straight back into the body."""
        if add(direction, self.direction) != (0, 0):
            self.direction = direction

    def next_head(self) -> Point:
        return add(self.head, self.direction)

    def move(self) -> None:
        self.body.insert(0, self.next_head())
        if self._pending_growth:
            self._pending_growth -= 1
        else:
            self.body.pop()

    def grow(self, amount: int = 1) -> None:
        self._pending_growth += amount

    def hits_itself(self) -> bool:
        return self.head in self.body[1:]
