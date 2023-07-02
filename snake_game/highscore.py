"""Load and save the best score between runs."""
import os
from pathlib import Path

DEFAULT_PATH = Path(
    os.environ.get("SNAKE_CLI_HIGHSCORE", Path.home() / ".snake_cli_highscore")
)


def load(path=DEFAULT_PATH):
    """Return the saved high score, or 0 if there is none or it is unreadable."""
    try:
        return int(Path(path).read_text(encoding="utf-8").strip())
    except (OSError, ValueError):
        return 0


def save(score, path=DEFAULT_PATH):
    """Store ``score`` if it beats the saved one and return the high score."""
    best = load(path)
    if score <= best:
        return best
    try:
        Path(path).write_text(f"{score}\n", encoding="utf-8")
    except OSError:
        pass  # failing to save the high score should not crash the game
    return score
