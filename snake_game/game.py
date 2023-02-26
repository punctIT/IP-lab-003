"""Curses game loop and drawing."""
import curses

from .food import spawn_food
from .snake import DOWN, LEFT, RIGHT, UP, Snake

KEY_TO_DIR = {
    curses.KEY_UP: UP,
    curses.KEY_DOWN: DOWN,
    curses.KEY_LEFT: LEFT,
    curses.KEY_RIGHT: RIGHT,
}


def hits_wall(cell, height, width):
    y, x = cell
    return y <= 0 or y >= height - 1 or x <= 0 or x >= width - 1


def draw(stdscr, snake, food, score):
    stdscr.erase()
    stdscr.border()
    stdscr.addstr(0, 2, f" Score: {score} ")
    stdscr.addch(food[0], food[1], "*")
    for y, x in snake.body:
        stdscr.addch(y, x, "#")
    stdscr.refresh()


def game_over(stdscr, score):
    height, width = stdscr.getmaxyx()
    message = f"GAME OVER - score: {score}"
    hint = "press any key to exit"
    stdscr.timeout(-1)
    stdscr.addstr(height // 2, (width - len(message)) // 2, message)
    stdscr.addstr(height // 2 + 1, (width - len(hint)) // 2, hint)
    stdscr.refresh()
    stdscr.getch()


def run(stdscr):
    curses.curs_set(0)
    stdscr.timeout(120)

    height, width = stdscr.getmaxyx()
    snake = Snake((height // 2, width // 2))
    food = spawn_food(height, width)
    score = 0

    while True:
        key = stdscr.getch()
        if key == ord("q"):
            return
        if key in KEY_TO_DIR:
            snake.turn(KEY_TO_DIR[key])

        snake.move()
        if hits_wall(snake.head, height, width) or snake.hits_itself():
            break

        if snake.head == food:
            snake.grow()
            score += 1
            food = spawn_food(height, width)

        draw(stdscr, snake, food, score)

    game_over(stdscr, score)
