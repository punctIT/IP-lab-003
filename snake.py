"""Snake in the terminal - single-file prototype."""
import curses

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


def main(stdscr):
    curses.curs_set(0)
    # getch() waits at most 120 ms, which doubles as the game tick
    stdscr.timeout(120)

    height, width = stdscr.getmaxyx()
    y, x = height // 2, width // 2
    snake = [(y, x), (y, x - 1), (y, x - 2)]
    direction = RIGHT

    while True:
        key = stdscr.getch()
        if key == ord("q"):
            return
        if key in KEY_TO_DIR:
            direction = KEY_TO_DIR[key]

        head_y, head_x = snake[0]
        snake.insert(0, (head_y + direction[0], head_x + direction[1]))
        snake.pop()

        stdscr.clear()
        for seg_y, seg_x in snake:
            stdscr.addch(seg_y, seg_x, "#")
        stdscr.refresh()


if __name__ == "__main__":
    curses.wrapper(main)
