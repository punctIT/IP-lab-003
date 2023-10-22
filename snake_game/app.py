"""Main loop: read keys, advance the game, draw it."""
import curses

from . import config, highscore
from .game import Game
from .renderer import Renderer
from .snake import DOWN, LEFT, RIGHT, UP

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


def play_round(stdscr, renderer, best, tick_ms, wrap):
    """Play a single round. Return the score, or None if the player quit."""
    height, width = stdscr.getmaxyx()
    game = Game(height, width, tick_ms=tick_ms, wrap=wrap)
    while True:
        # the delay shrinks as the level goes up
        stdscr.timeout(game.tick_ms)
        key = stdscr.getch()
        if key == config.KEY_QUIT:
            return None
        if key == config.KEY_PAUSE:
            game.toggle_pause()
        elif key in KEY_TO_DIR:
            game.turn(KEY_TO_DIR[key])

        game.step()
        if game.over:
            return game.score
        renderer.draw(game, best)


def ask_play_again(stdscr):
    stdscr.timeout(-1)
    while True:
        key = stdscr.getch()
        if key == config.KEY_RESTART:
            return True
        if key == config.KEY_QUIT:
            return False


def run(stdscr, tick_ms, wrap=False):
    curses.curs_set(0)
    renderer = Renderer(stdscr)
    best = highscore.load()
    while True:
        score = play_round(stdscr, renderer, best, tick_ms, wrap)
        if score is None:
            return
        new_record = score > best
        best = highscore.save(score)
        renderer.game_over(score, new_record)
        if not ask_play_again(stdscr):
            return
