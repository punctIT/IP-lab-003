# snake-cli

Snake in your terminal, written in Python with `curses`.

```
+- Score: 100  Best: 120  Level: 3 --------+
|                                          |
|    *                                     |
|                                          |
|          oooooooo@                       |
|          o                               |
|          ooo                             |
|                                          |
+------------------------------------------+
```

Eat the food (`*`) to grow. Hitting a wall or your own tail ends the
game. Every 5 pieces of food the level goes up and the snake gets
faster.

## Features

- three difficulty levels and a speed-up as the snake grows
- optional wrap mode where the walls are not deadly
- high score kept between runs
- pause and instant restart
- colors when the terminal supports them
- works on Linux, macOS and Windows

## Installation

Requires Python 3.8 or newer. From the root of the repository:

```
pip install .
```

On Windows this also installs `windows-curses`, because Python for
Windows does not include `curses`.

## Running

```
snake [options]
```

From the root of the repository `python -m snake_game [options]`
works as well.

| Option                 | Description                            |
| ---------------------- | -------------------------------------- |
| `-d`, `--difficulty`   | `easy`, `normal` (default) or `hard`   |
| `--wrap`               | the snake goes through the walls       |
| `--version`            | print the version and exit             |
| `-h`, `--help`         | list all options                       |

For example `snake -d hard --wrap`.

## Controls

| Key                      | Action                              |
| ------------------------ | ----------------------------------- |
| arrow keys / `w a s d`   | steer the snake                     |
| `p`                      | pause / resume                      |
| `r`                      | play again (on the game over screen) |
| `q`                      | quit                                |

## High score

The best score is saved in `~/.snake_cli_highscore`. Set the
`SNAKE_CLI_HIGHSCORE` environment variable to use another file, or
delete the file to start over.

## Project layout

```
snake_game/
    __main__.py    python -m snake_game
    cli.py         command-line options
    app.py         main loop: keys -> game -> renderer
    game.py        rules of the game (no curses here)
    snake.py       the Snake class
    food.py        food placement
    renderer.py    drawing and colors with curses
    highscore.py   loading and saving the best score
    config.py      speeds, characters and key bindings
tests/             unittest suite
```

## Tests

The game rules are tested with the standard `unittest` module, no
extra packages needed:

```
python -m unittest -v
```

## License

MIT, see [LICENSE](LICENSE).
