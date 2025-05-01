"""High score management module for Space Invaders game."""

from __future__ import annotations

import json
import os
from typing import Dict, Optional

from .config import HIGHSCORE_FILE


class HighScoreManager:
    """Manager class for handling high scores."""

    def __init__(self) -> None:
        """Initialize the high score manager.

        Returns:
            None
        """
        self.high_score: int = 0
        self._load_high_score()

    def _load_high_score(self) -> None:
        """Load high score from disk.

        Returns:
            None
        """
        if not os.path.exists(HIGHSCORE_FILE):
            self.high_score = 0
            return

        try:
            with open(HIGHSCORE_FILE, "r") as f:
                data = json.load(f)
                self.high_score = data.get("high_score", 0)
        except (json.JSONDecodeError, FileNotFoundError):
            # If file is corrupted or doesn't exist, start with 0
            self.high_score = 0

    def update(self, score: int) -> bool:
        """Update high score if the given score is higher.

        Args:
            score: Current score to check against high score

        Returns:
            bool: True if high score was updated, False otherwise
        """
        if score > self.high_score:
            self.high_score = score
            self._save_high_score()
            return True
        return False

    def _save_high_score(self) -> None:
        """Save high score to disk.

        Returns:
            None
        """
        data = {"high_score": self.high_score}
        try:
            with open(HIGHSCORE_FILE, "w") as f:
                json.dump(data, f)
        except (IOError, OSError):
            # If we can't save, just continue without saving
            pass

    def get_high_score(self) -> int:
        """Get the current high score.

        Returns:
            int: Current high score
        """
        return self.high_score

    def reset(self) -> None:
        """Reset high score to 0.

        Returns:
            None
        """
        self.high_score = 0
        self._save_high_score()
