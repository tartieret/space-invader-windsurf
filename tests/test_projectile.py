"""Test the projectile module."""

from __future__ import annotations

from typing import Any

import pygame

from src.projectile import Projectile, ProjectileManager


def test_projectile_initialization() -> None:
    """Test that projectiles initialize correctly."""
    # Create player projectile
    player_projectile = Projectile(100, 200, from_alien=False)
    
    # Check initial state
    assert player_projectile.rect.x == 100 - player_projectile.rect.width // 2
    assert player_projectile.rect.y == 200
    assert player_projectile.from_alien is False
    assert player_projectile.speed < 0  # Player projectiles move up
    
    # Create alien projectile
    alien_projectile = Projectile(300, 100, from_alien=True)
    
    # Check initial state
    assert alien_projectile.rect.x == 300 - alien_projectile.rect.width // 2
    assert alien_projectile.rect.y == 100
    assert alien_projectile.from_alien is True
    assert alien_projectile.speed > 0  # Alien projectiles move down


def test_projectile_update() -> None:
    """Test projectile movement and screen boundary detection."""
    # Create projectiles
    player_projectile = Projectile(100, 200, from_alien=False)
    alien_projectile = Projectile(300, 100, from_alien=True)
    
    # Test player projectile movement (up)
    initial_y = player_projectile.rect.y
    player_projectile.update()
    assert player_projectile.rect.y < initial_y
    
    # Test alien projectile movement (down)
    initial_y = alien_projectile.rect.y
    alien_projectile.update()
    assert alien_projectile.rect.y > initial_y
    
    # Test off-screen detection (top)
    player_projectile.rect.y = -10
    assert player_projectile.update() is False
    
    # Test off-screen detection (bottom)
    alien_projectile.rect.y = 610  # Assuming screen height of 600
    assert alien_projectile.update() is False


def test_projectile_manager() -> None:
    """Test the projectile manager functionality."""
    manager = ProjectileManager()
    
    # Test initial state
    assert len(manager.projectiles) == 0
    assert manager.cooldown_timer == 0
    
    # Test firing player projectile
    assert manager.fire(100, 200, from_alien=False) is True
    assert len(manager.projectiles) == 1
    assert manager.cooldown_timer > 0
    
    # Test cooldown prevents firing
    assert manager.fire(100, 200, from_alien=False) is False
    assert len(manager.projectiles) == 1
    
    # Test alien projectiles ignore cooldown
    assert manager.fire(300, 100, from_alien=True) is True
    assert len(manager.projectiles) == 2
    
    # Test get_player_projectiles and get_alien_projectiles
    player_projectiles = manager.get_player_projectiles()
    alien_projectiles = manager.get_alien_projectiles()
    assert len(player_projectiles) == 1
    assert len(alien_projectiles) == 1
    
    # Test clear
    manager.clear()
    assert len(manager.projectiles) == 0
    assert manager.cooldown_timer == 0


def test_projectile_manager_update() -> None:
    """Test that the projectile manager updates projectiles correctly."""
    manager = ProjectileManager()
    
    # Add projectiles
    manager.fire(100, 200, from_alien=False)
    manager.fire(300, 100, from_alien=True)
    assert len(manager.projectiles) == 2
    
    # Update should decrease cooldown
    initial_cooldown = manager.cooldown_timer
    manager.update()
    assert manager.cooldown_timer == initial_cooldown - 1
    
    # Move projectiles off-screen
    manager.projectiles[0].rect.y = -10  # Player projectile off top
    manager.projectiles[1].rect.y = 610  # Alien projectile off bottom
    
    # Update should remove off-screen projectiles
    manager.update()
    assert len(manager.projectiles) == 0
