"""Configuration settings for the Space Invaders game."""

from typing import Dict, Tuple

# Screen dimensions
SCREEN_WIDTH: int = 800
SCREEN_HEIGHT: int = 600
SCREEN_SIZE: Tuple[int, int] = (SCREEN_WIDTH, SCREEN_HEIGHT)

# Colors (R, G, B)
COLORS: Dict[str, Tuple[int, int, int]] = {
    "BLACK": (0, 0, 0),
    "WHITE": (255, 255, 255),
    "GREEN": (0, 255, 0),
    "RED": (255, 0, 0),
    "BLUE": (0, 0, 255),
    "YELLOW": (255, 255, 0),
    "CYAN": (0, 255, 255),
}

# Game settings
FPS: int = 60
TITLE: str = "Space Invaders"

# Player settings
PLAYER_SPEED: int = 5
PLAYER_SIZE: Tuple[int, int] = (50, 40)
PLAYER_LIVES: int = 3

# Projectile settings
PROJECTILE_SPEED: int = 7
PROJECTILE_SIZE: Tuple[int, int] = (4, 15)

# Alien settings
ALIEN_ROWS: int = 5
ALIEN_COLS: int = 11
ALIEN_H_SPACING: int = 10
ALIEN_V_SPACING: int = 10
ALIEN_H_SPEED: int = 1
ALIEN_V_STEP: int = 20
ALIEN_FIRE_RATE: float = 0.005  # Probability of firing per frame

# Level progression settings
LEVEL_SPEED_INCREASE: float = 0.2  # 20% increase in speed per level
LEVEL_FIRE_RATE_INCREASE: float = 0.3  # 30% increase in fire rate per level
MAX_LEVEL_SPEED_MULTIPLIER: float = 3.0  # Maximum speed multiplier
MAX_LEVEL_FIRE_RATE_MULTIPLIER: float = 5.0  # Maximum fire rate multiplier

# Barrier settings
BARRIER_COUNT: int = 4
BARRIER_SIZE: Tuple[int, int] = (80, 60)
BARRIER_BLOCK_SIZE: int = 10
BARRIER_HEALTH: int = 3

# Scoring
SCORE_VALUES: Dict[str, int] = {
    "SMALL": 10,  # Top row aliens
    "MEDIUM": 20,  # Middle row aliens
    "LARGE": 30,  # Bottom row aliens
    "UFO": 100,  # Special UFO that appears occasionally
}

# File paths
HIGHSCORE_FILE: str = "highscore.json"

# Asset paths
ASSET_DIR: str = "assets"
IMAGE_DIR: str = f"{ASSET_DIR}/images"
SOUND_DIR: str = f"{ASSET_DIR}/sounds"


# Game states
class GameState:
    """Enum-like class for game states."""

    MENU: int = 0
    PLAYING: int = 1
    PAUSED: int = 2
    GAME_OVER: int = 3
    HIGH_SCORE: int = 4
