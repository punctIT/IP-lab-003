"""Snake in the terminal - single-file prototype."""
import curses
import random

UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)

KEY_TO_DIR = {
    curses.KEY_UP: UP,
    curses.KEY_DOWN: DOWN,
    curses.KEY_LEFT: LEFT,
    curses.KEY_RIGHT: RIGHT,
}


def random_food(height, width):
    return (random.randint(1, height - 2), random.randint(1, width - 2))


def main(stdscr):
    curses.curs_set(0)
    # getch() waits at most 120 ms, which doubles as the game tick
    stdscr.timeout(120)

    height, width = stdscr.getmaxyx()
    y, x = height // 2, width // 2
    snake = [(y, x), (y, x - 1), (y, x - 2)]
    direction = RIGHT
    food = random_food(height, width)
    score = 0

    while True:
        key = stdscr.getch()
        if key == ord("q"):
            return
        if key in KEY_TO_DIR:
            new_dir = KEY_TO_DIR[key]
            # don't allow turning straight back into the body
            if (new_dir[0] + direction[0], new_dir[1] + direction[1]) != (0, 0):
                direction = new_dir

        head_y, head_x = snake[0]
        new_head = (head_y + direction[0], head_x + direction[1])
        snake.insert(0, new_head)

        if new_head == food:
            score += 1
            food = random_food(height, width)
        else:
            snake.pop()

        stdscr.clear()
        stdscr.addstr(0, 2, f" Score: {score} ")
        stdscr.addch(food[0], food[1], "*")
        for seg_y, seg_x in snake:
            stdscr.addch(seg_y, seg_x, "#")
        stdscr.refresh()


if __name__ == "__main__":
    curses.wrapper(main)
