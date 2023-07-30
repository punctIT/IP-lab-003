"""Curses game loop and drawing."""
import curses

from . import config, highscore
from .food import spawn_food
from .snake import DOWN, LEFT, RIGHT, UP, Snake

KEY_TO_DIR = {
    curses.KEY_UP: UP,
    curses.KEY_DOWN: DOWN,
    curses.KEY_LEFT: LEFT,
    curses.KEY_RIGHT: RIGHT,
    ord("w"): UP,
    ord("s"): DOWN,
    ord("a"): LEFT,
    ord("d"): RIGHT,
}


def hits_wall(cell, height, width):
    y, x = cell
    return y <= 0 or y >= height - 1 or x <= 0 or x >= width - 1


def center(stdscr, y, text, attr=0):
    _, width = stdscr.getmaxyx()
    stdscr.addstr(y, max(0, (width - len(text)) // 2), text, attr)


def draw(stdscr, snake, food, score, best, paused=False):
    stdscr.erase()
    stdscr.border()
    stdscr.addstr(0, 2, f" Score: {score}  Best: {max(score, best)} ")
    stdscr.addch(food[0], food[1], config.FOOD)
    for y, x in snake.body[1:]:
        stdscr.addch(y, x, config.SNAKE_BODY)
    stdscr.addch(snake.head[0], snake.head[1], config.SNAKE_HEAD)
    if paused:
        height, _ = stdscr.getmaxyx()
        center(stdscr, height // 2, " PAUSED ", curses.A_REVERSE)
    stdscr.refresh()


def play_round(stdscr, best):
    """Play a single round. Return the score, or None if the player quit."""
    height, width = stdscr.getmaxyx()
    snake = Snake((height // 2, width // 2), length=config.START_LENGTH)
    food = spawn_food(height, width, snake.body)
    score = 0
    paused = False

    while True:
        key = stdscr.getch()
        if key == config.KEY_QUIT:
            return None
        if key == config.KEY_PAUSE:
            paused = not paused
        elif key in KEY_TO_DIR and not paused:
            snake.turn(KEY_TO_DIR[key])

        if not paused:
            snake.move()
            if hits_wall(snake.head, height, width) or snake.hits_itself():
                return score
            if snake.head == food:
                snake.grow()
                score += config.POINTS_PER_FOOD
                food = spawn_food(height, width, snake.body)
                if food is None:  # the snake fills the whole board
                    return score

        draw(stdscr, snake, food, score, best, paused)


def game_over(stdscr, score, new_record):
    """Show the final score. Return True if the player wants another round."""
    height, _ = stdscr.getmaxyx()
    center(stdscr, height // 2 - 1, f" GAME OVER - score: {score} ")
    if new_record:
        center(stdscr, height // 2, " New high score! ", curses.A_BOLD)
    center(stdscr, height // 2 + 1, " r: play again   q: quit ")
    stdscr.refresh()
    stdscr.timeout(-1)
    while True:
        key = stdscr.getch()
        if key == config.KEY_RESTART:
            return True
        if key == config.KEY_QUIT:
            return False


def run(stdscr, tick_ms):
    curses.curs_set(0)
    best = highscore.load()
    while True:
        stdscr.timeout(tick_ms)
        score = play_round(stdscr, best)
        if score is None:
            return
        new_record = score > best
        best = highscore.save(score)
        if not game_over(stdscr, score, new_record):
            return
