"""The snake: its body, direction and growth."""
from .utils import add

UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)


class Snake:
    def __init__(self, head, length=3, direction=RIGHT):
        self.direction = direction
        # build the body behind the head, opposite to the direction
        self.body = [
            (head[0] - direction[0] * i, head[1] - direction[1] * i)
            for i in range(length)
        ]
        self._pending_growth = 0

    @property
    def head(self):
        return self.body[0]

    def turn(self, direction):
        """Change direction, ignoring a turn straight back into the body."""
        if add(direction, self.direction) != (0, 0):
            self.direction = direction

    def next_head(self):
        return add(self.head, self.direction)

    def move(self):
        self.body.insert(0, self.next_head())
        if self._pending_growth:
            self._pending_growth -= 1
        else:
            self.body.pop()

    def grow(self, amount=1):
        self._pending_growth += amount

    def hits_itself(self):
        return self.head in self.body[1:]
