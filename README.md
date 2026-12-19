# Chess Application

[![CI](https://github.com/kleinpanic/chess/actions/workflows/ci.yml/badge.svg)](https://github.com/kleinpanic/chess/actions/workflows/ci.yml)

A Python-based chess game for the terminal. You play against the Stockfish engine on a board drawn with `curses`, and you move pieces with the mouse.

## Project Structure

```
chess/
├── chess                  # The game (a single Python script, run directly)
├── install.sh             # System-wide installer (Debian/Ubuntu)
├── requirements.txt       # Python dependencies
├── requirements-dev.txt   # Plus ruff and pytest
├── pyproject.toml         # ruff and pytest settings
└── tests/                 # Headless tests (no terminal or engine needed)
```

## Features

- **Play against Stockfish:** the engine is driven through [python-chess](https://python-chess.readthedocs.io/)'s UCI support.
- **Random side:** you're assigned White or Black at random, and the board is flipped so your pieces are at the bottom.
- **Mouse controls:** click a piece to select it (its legal moves are highlighted), then click the destination.
- **Undo/redo:** take back your last move together with the engine's reply, and replay it.
- **Move history:** shown to the left of the board.
- **Difficulty 1-20:** sets how long Stockfish thinks per move, from 1.0 s at level 1 to 2.9 s at level 20. It does not change Stockfish's skill level.

## Requirements

- **Operating System:** Linux (the installer uses `apt-get`, so Debian/Ubuntu)
- **Python:** 3.10 or newer (CI runs 3.10, 3.12 and 3.13)
- **Stockfish:** on your `PATH`, or at `/usr/games/stockfish` (where Debian/Ubuntu's `stockfish` package puts it)
- **Terminal:** at least 60 columns x 26 rows, with mouse support and a font that has the Unicode chess symbols (♔♕♖♗♘♙). 256-color terminals get the brown board; 8-color terminals get a yellow/red one.
- **Privileges:** sudo, for `apt-get` and the system-wide install

## Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/kleinpanic/chess.git
   cd chess
   ```

2. **Run the installation script:**

   ```bash
   ./install.sh
   ```

   The script will:

   - Check for `python3` and `stockfish`, and offer to install them with `apt-get` if they're missing.
   - Create a virtual environment at `/lib/python-venvs/chess` and install `requirements.txt` into it. (If that fails, install `python3-venv`.)
   - Install the game to `/usr/local/bin/chess`, set to run with that virtual environment.

### Without the installer

```bash
sudo apt-get install stockfish
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python chess
```

## Usage

```bash
chess
```

1. Type a difficulty from 1 to 20 and press Enter.
2. The game tells you which side you're playing; press any key to start. If you're Black, Stockfish moves first.
3. Click one of your pieces, then click the square to move it to. Clicking an illegal square cancels the selection. Pawns that reach the last rank promote to a queen.

| Key / action | What it does |
| --- | --- |
| Left click | Select a piece / move it |
| `u` | Undo your last move and the engine's reply |
| `r` | Redo a move pair you just undid |
| `q` | Quit |

When the game ends (checkmate, stalemate, insufficient material, or the 75-move or fivefold-repetition rules), the result is shown; press `q` to exit.

## Development

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/ruff check .
.venv/bin/pytest
```

CI runs the same lint and tests on every push to `main` and on pull requests.

## Contributing

Contributions are welcome! If you encounter any issues or have suggestions for improvements:

1. Fork the repository
2. Create a feature branch
3. Commit your changes and open a pull request

## License

GPL-3.0. See [LICENSE](LICENSE).
