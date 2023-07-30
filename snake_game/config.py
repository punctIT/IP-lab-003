"""Settings for the game, in one place."""

# Delay between two game ticks in milliseconds, per difficulty level.
DIFFICULTIES = {
    "easy": 160,
    "normal": 110,
    "hard": 70,
}

# Length of the snake at the start of a round.
START_LENGTH = 3

# Points for each piece of food.
POINTS_PER_FOOD = 10

# Characters used to draw the board.
SNAKE_HEAD = "@"
SNAKE_BODY = "o"
FOOD = "*"

# Keys, besides the arrow keys and WASD.
KEY_QUIT = ord("q")
KEY_PAUSE = ord("p")
KEY_RESTART = ord("r")
