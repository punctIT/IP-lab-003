"""Drawing the game on the terminal with curses."""
import curses

from . import config

# color pair numbers
SNAKE = 1
FOOD = 2
TEXT = 3


class Renderer:
    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.colors = curses.has_colors()
        if self.colors:
            curses.start_color()
            try:
                curses.use_default_colors()
                background = -1
            except curses.error:
                background = curses.COLOR_BLACK
            curses.init_pair(SNAKE, curses.COLOR_GREEN, background)
            curses.init_pair(FOOD, curses.COLOR_RED, background)
            curses.init_pair(TEXT, curses.COLOR_YELLOW, background)

    def style(self, pair, bold=False):
        attr = curses.color_pair(pair) if self.colors else 0
        return (attr | curses.A_BOLD) if bold else attr

    def center(self, y, text, attr=0):
        _, width = self.stdscr.getmaxyx()
        self.stdscr.addstr(y, max(0, (width - len(text)) // 2), text, attr)

    def draw(self, game, best):
        scr = self.stdscr
        scr.erase()
        if game.wrap:
            # dimmed border: the walls are not deadly in wrap mode
            scr.attron(curses.A_DIM)
            scr.border()
            scr.attroff(curses.A_DIM)
        else:
            scr.border()
        header = (
            f" Score: {game.score}  Best: {max(game.score, best)}"
            f"  Level: {game.level} "
        )
        scr.addstr(0, 2, header, self.style(TEXT, bold=True))
        if game.food is not None:
            y, x = game.food
            scr.addch(y, x, config.FOOD, self.style(FOOD, bold=True))
        for y, x in game.snake.body[1:]:
            scr.addch(y, x, config.SNAKE_BODY, self.style(SNAKE))
        y, x = game.snake.head
        scr.addch(y, x, config.SNAKE_HEAD, self.style(SNAKE, bold=True))
        if game.paused:
            self.center(game.height // 2, " PAUSED ", curses.A_REVERSE)
        scr.refresh()

    def game_over(self, score, new_record):
        mid = self.stdscr.getmaxyx()[0] // 2
        self.center(mid - 1, f" GAME OVER - score: {score} ", self.style(TEXT, bold=True))
        if new_record:
            self.center(mid, " New high score! ", self.style(FOOD, bold=True))
        self.center(mid + 1, " r: play again   q: quit ")
        self.stdscr.refresh()
