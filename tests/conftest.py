"""Pytest configuration file for Space Invaders tests."""

import os
import sys
from typing import Any

import pytest

# Add the project root directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


@pytest.fixture
def mock_pygame(monkeypatch: Any) -> None:
    """Mock pygame for headless testing.
    
    Args:
        monkeypatch: Pytest's monkeypatch fixture
        
    Returns:
        None
    """
    # Mock pygame.init
    def mock_init() -> tuple[int, int]:
        return (6, 0)  # Simulate 6 modules loaded successfully, 0 failed
    
    # Mock pygame.display.set_mode
    def mock_set_mode(size: tuple[int, int], flags: int = 0, depth: int = 0) -> Any:
        class MockSurface:
            def fill(self, color: tuple[int, int, int]) -> None:
                pass
                
            def blit(self, source: Any, dest: tuple[int, int], area: Any = None) -> Any:
                pass
                
            def get_width(self) -> int:
                return size[0]
                
            def get_height(self) -> int:
                return size[1]
        
        return MockSurface()
    
    # Mock pygame.time.Clock
    class MockClock:
        def tick(self, framerate: int) -> float:
            return 16.7  # ~60 FPS
            
        def get_fps(self) -> float:
            return 60.0
    
    # Mock pygame.font.Font
    class MockFont:
        def __init__(self, font_name: str, size: int) -> None:
            self.font_name = font_name
            self.size = size
            
        def render(self, text: str, antialias: bool, color: tuple[int, int, int]) -> Any:
            class MockRenderedText:
                def get_width(self) -> int:
                    return len(text) * 10
                    
                def get_height(self) -> int:
                    return 20
            
            return MockRenderedText()
    
    # Define pygame constants for events
    class MockPygameConstants:
        QUIT = 1
        KEYDOWN = 2
        VIDEORESIZE = 3
        RESIZABLE = 4
        K_ESCAPE = 27
        K_RETURN = 13
        K_r = 114
    
    # Apply the mocks
    monkeypatch.setattr("pygame.init", mock_init)
    monkeypatch.setattr("pygame.display.set_mode", mock_set_mode)
    monkeypatch.setattr("pygame.time.Clock", MockClock)
    monkeypatch.setattr("pygame.font.Font", MockFont)
    monkeypatch.setattr("pygame.quit", lambda: None)
    monkeypatch.setattr("pygame.display.flip", lambda: None)
    monkeypatch.setattr("pygame.display.set_caption", lambda x: None)
    monkeypatch.setattr("pygame.time.get_ticks", lambda: 0)
    
    # Mock event handling
    def mock_event_get(events=None):
        return events if events else []
    
    monkeypatch.setattr("pygame.event.get", mock_event_get)
    
    # Add pygame constants
    for attr_name, attr_value in vars(MockPygameConstants).items():
        if not attr_name.startswith("__"):
            monkeypatch.setattr(f"pygame.{attr_name}", attr_value)
