"""Rules of the game, independent of how it is displayed."""
import random

from . import config
from .food import spawn_food
from .snake import Snake


class Game:
    """State of a single round."""

    def __init__(self, height, width, rng=random):
        self.height = height
        self.width = width
        self.rng = rng
        self.snake = Snake((height // 2, width // 2), length=config.START_LENGTH)
        self.food = spawn_food(height, width, self.snake.body, rng)
        self.score = 0
        self.paused = False
        self.over = False

    def hits_wall(self, cell):
        y, x = cell
        return y <= 0 or y >= self.height - 1 or x <= 0 or x >= self.width - 1

    def turn(self, direction):
        if not self.paused:
            self.snake.turn(direction)

    def toggle_pause(self):
        self.paused = not self.paused

    def step(self):
        """Advance the round by one tick."""
        if self.paused or self.over:
            return
        self.snake.move()
        if self.hits_wall(self.snake.head) or self.snake.hits_itself():
            self.over = True
            return
        if self.snake.head == self.food:
            self.snake.grow()
            self.score += config.POINTS_PER_FOOD
            self.food = spawn_food(self.height, self.width, self.snake.body, self.rng)
            if self.food is None:  # the snake fills the whole board
                self.over = True
