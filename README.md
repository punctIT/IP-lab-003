# snake-cli

A small Snake game that runs in the terminal, written in Python with
`curses`.

Eat the food (`*`) to grow. Hitting a wall or your own tail ends the
game. Every 5 pieces of food the level goes up and the snake gets
faster.

## Requirements

- Python 3.8 or newer
- on Windows, the `windows-curses` package (Python for Windows does
  not include `curses`)

```
pip install -r requirements.txt
```

On Linux and macOS the command above installs nothing, `curses` is
already part of Python.

## Running

From the root of the repository:

```
python -m snake_game [options]
```

| Option                 | Description                            |
| ---------------------- | -------------------------------------- |
| `-d`, `--difficulty`   | `easy`, `normal` (default) or `hard`   |
| `--wrap`               | the snake goes through the walls       |
| `--version`            | print the version and exit             |
| `-h`, `--help`         | list all options                       |

For example `python -m snake_game -d hard --wrap`.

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

## Tests

The game rules are tested with the standard `unittest` module, no
extra packages needed:

```
python -m unittest -v
```
