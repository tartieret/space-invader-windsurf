# Space Invaders

A classic Space Invaders arcade game implemented in Python using Pygame. This project was fully built in less than 1 hour using Windsurf with "vibe coding".

![Space Invaders Screenshot](screenshot.png)

## Features

- Player-controlled spaceship that can move and shoot
- Multiple rows of aliens that move and fire back
- Destructible barriers for player protection
- Scoring system with high score tracking
- Multiple game levels with increasing difficulty
- Sound effects and background music

## Requirements

- Python 3.8 or higher
- Pygame 2.5.2
- Additional dependencies listed in `requirements.txt`

## Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/tartieret/space-invader-windsurf
   cd space-invader-windsurf
   ```

2. Create a virtual environment:

   ```bash
   python3 -m venv .venv
   ```

3. Activate the virtual environment:
   - On Windows:

     ```bash
     .venv\Scripts\activate
     ```

   - On macOS/Linux:

     ```bash
     source .venv/bin/activate
     ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## How to Play

1. Activate the virtual environment (if not already activated)
2. Run the game:

   ```bash
   python run_game.py
   ```

3. Game Controls:
   - Left/Right Arrow Keys: Move spaceship
   - Spacebar: Shoot
   - P: Pause game
   - ESC: Return to main menu

## Development

### Project Structure

```
game/
├── assets/               # Sprites, sound effects, music
│   ├── images/
│   └── sounds/
├── src/
│   ├── __init__.py
│   ├── main.py           # Entry-point & game loop
│   ├── config.py         # Global constants & settings
│   ├── player.py         # Player ship entity
│   ├── alien.py          # Alien entity & fleet logic
│   ├── projectile.py     # Bullets & collision helpers
│   ├── barrier.py        # Defensive barriers
│   ├── ui.py             # Menus, HUD, game states
│   └── sound.py          # Wrapper around pygame.mixer
├── tests/                # pytest test-suite
│   ├── conftest.py
│   └── test_*.py
├── requirements.txt      # Pinned deps (pygame, pytest, ruff, …)
├── README.md             # Installation & play instructions
└── docs/                 # Design docs & diagrams (optional)
```

### Testing

Run tests with pytest:

```bash
pytest
```

### Linting

Format and lint code with Ruff:

```bash
ruff check .
ruff format .
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Original Space Invaders game created by Tomohiro Nishikado
- Pygame community for their excellent documentation and examples
