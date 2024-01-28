# Changelog

## 1.0.0 - 2024-01-28

First stable release.

### Added

- Snake in the terminal with `curses`, started with the `snake`
  command or `python -m snake_game`
- Difficulty levels: `--difficulty easy|normal|hard`
- `--wrap` mode where the snake goes through the walls
- The game speeds up every 5 pieces of food
- High score saved in `~/.snake_cli_highscore`
- Pause (`p`), play again (`r`) and quit (`q`) keys, WASD controls
- Colors on terminals that support them
- Windows support through `windows-curses`
- Test suite running on Linux, Windows and macOS in GitHub Actions

### Fixed

- Food could spawn on top of the snake
- Pressing two direction keys within one tick could turn the snake
  back into its own body
- The board flickered on every tick
