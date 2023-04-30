# snake-cli

A small Snake game that runs in the terminal, written in Python with
`curses`.

Eat the food (`*`) to grow. Hitting a wall or your own tail ends the
game.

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
python -m snake_game
```

Use the arrow keys to steer and `q` to quit.

## Tests

The game rules are tested with the standard `unittest` module, no
extra packages needed:

```
python -m unittest -v
```
