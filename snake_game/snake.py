"""The snake: its body, direction and growth."""
from typing import List, Optional, Tuple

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
        self.last_move = direction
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
        """Change direction, ignoring a turn straight back into the body.

        Reversals are checked against the direction of the last *move*,
        not the last accepted turn: otherwise pressing up and then left
        within one tick while moving right points the snake back into
        its own neck.
        """
        if add(direction, self.last_move) != (0, 0):
            self.direction = direction

    def next_head(self) -> Point:
        return add(self.head, self.direction)

    def move(self, head: Optional[Point] = None) -> None:
        """Move one cell forward, or to ``head`` when wrapping around."""
        self.body.insert(0, head if head is not None else self.next_head())
        self.last_move = self.direction
        if self._pending_growth:
            self._pending_growth -= 1
        else:
            self.body.pop()

    def grow(self, amount: int = 1) -> None:
        self._pending_growth += amount

    def hits_itself(self) -> bool:
        return self.head in self.body[1:]
