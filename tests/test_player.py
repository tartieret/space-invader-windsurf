"""Test the player module."""

from __future__ import annotations

from typing import Any

import pygame

from src.player import Player


def test_player_initialization() -> None:
    """Test that the player initializes correctly."""
    # Create a player
    player = Player(100, 200)
    
    # Check initial state
    assert player.rect.x == 100
    assert player.rect.y == 200
    assert player.is_moving_left is False
    assert player.is_moving_right is False
    assert player.lives > 0


def test_player_movement(mock_pygame: Any) -> None:
    """Test player movement and boundary clamping.
    
    Args:
        mock_pygame: Fixture that mocks pygame for headless testing
    """
    # Create a player
    player = Player(100, 200)
    screen_width = 800
    
    # Test movement right
    player.is_moving_right = True
    player.update(screen_width)
    assert player.rect.x > 100
    
    # Test movement left
    player.is_moving_right = False
    player.is_moving_left = True
    initial_x = player.rect.x
    player.update(screen_width)
    assert player.rect.x < initial_x
    
    # Test left boundary clamping
    player.rect.x = -10
    player.update(screen_width)
    assert player.rect.x == 0
    
    # Test right boundary clamping
    player.rect.x = screen_width + 10
    player.update(screen_width)
    assert player.rect.right == screen_width


def test_player_key_handling(mock_pygame: Any) -> None:
    """Test player key handling.
    
    Args:
        mock_pygame: Fixture that mocks pygame for headless testing
    """
    # Create a player
    player = Player(100, 200)
    
    # Test key down events
    player.handle_keydown(pygame.K_LEFT)
    assert player.is_moving_left is True
    assert player.is_moving_right is False
    
    player.handle_keydown(pygame.K_RIGHT)
    assert player.is_moving_left is True
    assert player.is_moving_right is True
    
    # Test key up events
    player.handle_keyup(pygame.K_LEFT)
    assert player.is_moving_left is False
    assert player.is_moving_right is True
    
    player.handle_keyup(pygame.K_RIGHT)
    assert player.is_moving_left is False
    assert player.is_moving_right is False


def test_player_reset() -> None:
    """Test player reset functionality."""
    # Create a player
    player = Player(100, 200)
    
    # Change state
    player.is_moving_left = True
    player.is_moving_right = True
    player.rect.x = 300
    player.rect.y = 400
    
    # Reset player
    player.reset(150, 250)
    
    # Check reset state
    assert player.rect.x == 150
    assert player.rect.y == 250
    assert player.is_moving_left is False
    assert player.is_moving_right is False
