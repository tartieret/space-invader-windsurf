"""Test the alien module."""

from __future__ import annotations

import pygame

from src.alien import Alien, AlienFleet


def test_alien_initialization() -> None:
    """Test that aliens initialize correctly."""
    # Create aliens of different types
    small_alien = Alien(100, 50, "SMALL")
    medium_alien = Alien(200, 100, "MEDIUM")
    large_alien = Alien(300, 150, "LARGE")
    
    # Check positions
    assert small_alien.rect.x == 100
    assert small_alien.rect.y == 50
    assert medium_alien.rect.x == 200
    assert medium_alien.rect.y == 100
    assert large_alien.rect.x == 300
    assert large_alien.rect.y == 150
    
    # Check types and points
    assert small_alien.alien_type == "SMALL"
    assert medium_alien.alien_type == "MEDIUM"
    assert large_alien.alien_type == "LARGE"
    assert small_alien.points > 0
    assert medium_alien.points > 0
    assert large_alien.points > 0
    
    # Check animation state
    assert small_alien.animation_frame == 0
    assert small_alien.animation_timer == 0


def test_alien_animation() -> None:
    """Test alien animation updates."""
    alien = Alien(100, 50, "SMALL")
    
    # Initial state
    assert alien.animation_frame == 0
    assert alien.animation_timer == 0
    
    # Update once (shouldn't change frame yet)
    alien.update()
    assert alien.animation_timer == 1
    assert alien.animation_frame == 0
    
    # Update until frame changes
    for _ in range(alien.animation_speed - 1):
        alien.update()
    
    # Frame should have changed
    assert alien.animation_timer == 0
    assert alien.animation_frame == 1
    
    # Update until frame changes back
    for _ in range(alien.animation_speed):
        alien.update()
    
    # Frame should have changed back
    assert alien.animation_timer == 0
    assert alien.animation_frame == 0


def test_alien_fleet_creation() -> None:
    """Test alien fleet creation."""
    # Create a fleet
    fleet = AlienFleet(800)
    
    # Check fleet properties
    assert len(fleet.aliens) > 0
    assert fleet.direction == 1
    assert fleet.move_timer == 0
    
    # Check alien positions (should be in a grid)
    x_positions = set()
    y_positions = set()
    
    for alien in fleet.aliens:
        x_positions.add(alien.rect.x)
        y_positions.add(alien.rect.y)
    
    # Should have multiple rows and columns
    assert len(x_positions) > 1
    assert len(y_positions) > 1


def test_alien_fleet_movement() -> None:
    """Test alien fleet movement."""
    # Create a fleet
    fleet = AlienFleet(800)
    
    # Store initial positions
    initial_positions = [(alien.rect.x, alien.rect.y) for alien in fleet.aliens]
    
    # Update until movement occurs
    moved = False
    for _ in range(fleet.move_delay + 1):
        fleet.update()
        
        # Check if aliens have moved
        current_positions = [(alien.rect.x, alien.rect.y) for alien in fleet.aliens]
        if current_positions != initial_positions:
            moved = True
            break
    
    # Aliens should have moved
    assert moved
    
    # Check direction of movement
    if fleet.direction > 0:
        # Moving right
        for i, alien in enumerate(fleet.aliens):
            assert alien.rect.x > initial_positions[i][0]
    else:
        # Moving left
        for i, alien in enumerate(fleet.aliens):
            assert alien.rect.x < initial_positions[i][0]


def test_alien_fleet_edge_detection() -> None:
    """Test alien fleet edge detection and direction change."""
    # Create a fleet with a small screen width to force edge detection
    fleet = AlienFleet(300)
    
    # Force aliens to the edge
    for alien in fleet.aliens:
        alien.rect.x = 250
    
    # Initial direction
    initial_direction = fleet.direction
    
    # Update until direction changes
    direction_changed = False
    y_increased = False
    
    for _ in range(fleet.move_delay * 2):
        fleet.update()
        
        # Check if direction changed
        if fleet.direction != initial_direction:
            direction_changed = True
        
        # Check if aliens moved down
        for alien in fleet.aliens:
            if alien.rect.y > 50:  # Initial y position is 50
                y_increased = True
                break
        
        if direction_changed and y_increased:
            break
    
    # Direction should have changed and aliens should have moved down
    assert direction_changed
    assert y_increased


def test_alien_fleet_firing() -> None:
    """Test alien fleet firing projectiles."""
    # Create a fleet
    fleet = AlienFleet(800)
    
    # Force firing by setting a high probability
    original_random = __import__("random").random
    
    try:
        # Mock random to always return 0.01 (below firing threshold)
        __import__("random").random = lambda: 0.01
        
        # Update fleet
        fleet.update()
        
        # Should have fired at least one projectile
        assert len(fleet.projectile_manager.projectiles) > 0
        
        # Check projectile properties
        for projectile in fleet.projectile_manager.projectiles:
            assert projectile.from_alien is True
            assert projectile.speed > 0  # Moving down
    finally:
        # Restore original random function
        __import__("random").random = original_random
