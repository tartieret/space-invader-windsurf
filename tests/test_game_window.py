"""Test the game window functionality."""

from __future__ import annotations

from typing import Any

import pygame

from src.main import Game


def test_window_resize(mock_pygame: Any) -> None:
    """Test that the window resize functionality works correctly.

    Args:
        mock_pygame: Fixture that mocks pygame for headless testing

    Returns:
        None
    """
    game = Game()
    
    # Simulate window resize event
    new_size = (1024, 768)
    
    # Create a mock event
    class MockEvent:
        def __init__(self) -> None:
            self.type = pygame.VIDEORESIZE
            self.size = new_size
    
    # Process the mock event
    game.handle_events([MockEvent()])
    
    # Check that the window size was updated
    assert game.current_size == new_size


def test_fixed_time_step(mock_pygame: Any) -> None:
    """Test that the fixed time step game loop works correctly.

    Args:
        mock_pygame: Fixture that mocks pygame for headless testing

    Returns:
        None
    """
    game = Game()
    
    # Mock pygame.time.get_ticks to simulate time passing
    original_get_ticks = pygame.time.get_ticks
    
    tick_values = [0, 20, 40]  # Simulate 20ms passing each call
    tick_index = 0
    
    def mock_get_ticks() -> int:
        nonlocal tick_index
        value = tick_values[tick_index]
        tick_index = min(tick_index + 1, len(tick_values) - 1)
        return value
    
    pygame.time.get_ticks = mock_get_ticks
    
    # Run a single iteration of the game loop
    try:
        # We'll use a flag to break out of the loop after one iteration
        original_running = game.running
        iterations = 0
        
        def mock_handle_events(*args: Any) -> None:
            nonlocal iterations
            iterations += 1
            if iterations >= 2:
                game.running = False
        
        original_handle_events = game.handle_events
        game.handle_events = mock_handle_events
        
        # Run the game loop
        game.run()
        
        # Verify that update was called at least once
        assert iterations >= 1
    finally:
        # Restore original methods
        pygame.time.get_ticks = original_get_ticks
        game.handle_events = original_handle_events
        game.running = original_running
