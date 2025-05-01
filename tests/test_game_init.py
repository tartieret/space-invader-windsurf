"""Test the game initialization."""

from __future__ import annotations

from typing import Any

from src.config import GameState
from src.main import Game


def test_game_initialization(mock_pygame: Any) -> None:
    """Test that the Game class initializes correctly.

    Args:
        mock_pygame: Fixture that mocks pygame for headless testing

    Returns:
        None
    """
    # Create a game instance
    game = Game()

    # Check initial state
    assert game.running is True
    assert game.state == GameState.MENU
    assert game.screen is not None
    assert game.clock is not None


def test_game_render_methods(mock_pygame: Any) -> None:
    """Test that the game render methods don't raise exceptions.

    Args:
        mock_pygame: Fixture that mocks pygame for headless testing

    Returns:
        None
    """
    game = Game()

    # Test each render method
    game._render_menu()
    game._render_game()
    game._render_pause()
    game._render_game_over()

    # Test full render with different states
    game.state = GameState.MENU
    game.render()

    game.state = GameState.PLAYING
    game.render()

    game.state = GameState.PAUSED
    game.render()

    game.state = GameState.GAME_OVER
    game.render()


def test_game_update(mock_pygame: Any) -> None:
    """Test that the game update method doesn't raise exceptions.

    Args:
        mock_pygame: Fixture that mocks pygame for headless testing

    Returns:
        None
    """
    game = Game()
    game.update()
    assert game.fps_text is not None
