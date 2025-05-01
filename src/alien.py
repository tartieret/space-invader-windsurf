"""Alien module for Space Invaders game."""

from __future__ import annotations

import random
from typing import Dict, List, Optional

import pygame
from .config import (
    ALIEN_COLS,
    ALIEN_FIRE_RATE,
    ALIEN_H_SPACING,
    ALIEN_H_SPEED,
    ALIEN_ROWS,
    ALIEN_V_SPACING,
    ALIEN_V_STEP,
    COLORS,
    LEVEL_FIRE_RATE_INCREASE,
    LEVEL_SPEED_INCREASE,
    MAX_LEVEL_FIRE_RATE_MULTIPLIER,
    MAX_LEVEL_SPEED_MULTIPLIER,
    SCORE_VALUES,
    SCREEN_HEIGHT,
)
from .projectile import ProjectileManager
from .sound import SoundManager


class Alien:
    """Class representing a single alien enemy."""

    def __init__(self, x: int, y: int, alien_type: str) -> None:
        """Initialize a new alien.

        Args:
            x: X-coordinate of the alien
            y: Y-coordinate of the alien
            alien_type: Type of alien ("SMALL", "MEDIUM", or "LARGE")

        Returns:
            None
        """
        self.rect = pygame.Rect(x, y, 40, 30)  # Default size
        self.alien_type = alien_type
        self.points = SCORE_VALUES[alien_type]

        # Set color based on alien type
        if alien_type == "SMALL":
            self.color = COLORS["RED"]
        elif alien_type == "MEDIUM":
            self.color = COLORS["GREEN"]
        else:  # LARGE
            self.color = COLORS["BLUE"]

        # Animation state
        self.animation_frame = 0
        self.animation_timer = 0
        self.animation_speed = 30  # Frames between animation updates

    def update(self) -> None:
        """Update the alien animation.

        Returns:
            None
        """
        # Update animation
        self.animation_timer += 1
        if self.animation_timer >= self.animation_speed:
            self.animation_timer = 0
            self.animation_frame = 1 - self.animation_frame  # Toggle between 0 and 1

    def draw(self, surface: pygame.Surface) -> None:
        """Draw the alien on the given surface.

        Args:
            surface: Pygame surface to draw on

        Returns:
            None
        """
        # Base shape
        pygame.draw.rect(surface, self.color, self.rect)

        # Draw different shapes based on animation frame
        if self.animation_frame == 0:
            # Draw "arms" down
            pygame.draw.rect(
                surface,
                self.color,
                pygame.Rect(
                    self.rect.left - 5,
                    self.rect.centery,
                    5,
                    self.rect.height // 2,
                ),
            )
            pygame.draw.rect(
                surface,
                self.color,
                pygame.Rect(
                    self.rect.right,
                    self.rect.centery,
                    5,
                    self.rect.height // 2,
                ),
            )
        else:
            # Draw "arms" up
            pygame.draw.rect(
                surface,
                self.color,
                pygame.Rect(
                    self.rect.left - 5,
                    self.rect.top,
                    5,
                    self.rect.height // 2,
                ),
            )
            pygame.draw.rect(
                surface,
                self.color,
                pygame.Rect(
                    self.rect.right,
                    self.rect.top,
                    5,
                    self.rect.height // 2,
                ),
            )


class AlienFleet:
    """Class managing a fleet of aliens."""

    def __init__(self, screen_width: int) -> None:
        """Initialize the alien fleet.

        Args:
            screen_width: Width of the game screen

        Returns:
            None
        """
        self.screen_width = screen_width
        self.aliens: List[Alien] = []
        self.direction = 1  # 1 for right, -1 for left
        self.base_speed = ALIEN_H_SPEED
        self.speed = self.base_speed
        self.base_fire_rate = ALIEN_FIRE_RATE
        self.fire_rate = self.base_fire_rate
        self.level = 1
        self.projectile_manager = ProjectileManager()
        self.sound_manager = SoundManager()
        self.move_timer = 0
        self.move_delay = 30  # Frames between moves
        self._create_fleet()

    def _create_fleet(self) -> None:
        """Create the initial alien fleet formation.

        Returns:
            None
        """
        # Clear any existing aliens
        self.aliens.clear()

        # Calculate starting position to center the fleet
        alien_width = 40
        alien_height = 30
        total_width = ALIEN_COLS * (alien_width + ALIEN_H_SPACING) - ALIEN_H_SPACING
        start_x = (self.screen_width - total_width) // 2

        # Create the alien grid
        for row in range(ALIEN_ROWS):
            for col in range(ALIEN_COLS):
                x = start_x + col * (alien_width + ALIEN_H_SPACING)
                y = 50 + row * (alien_height + ALIEN_V_SPACING)

                # Determine alien type based on row
                if row < 1:
                    alien_type = "SMALL"
                elif row < 3:
                    alien_type = "MEDIUM"
                else:
                    alien_type = "LARGE"

                self.aliens.append(Alien(x, y, alien_type))

    def update(self) -> bool:
        """Update the alien fleet position and state.

        Returns:
            bool: True if the fleet has reached the bottom of the screen, False otherwise
        """
        # Update all aliens' animation
        for alien in self.aliens:
            alien.update()

        # Update projectiles
        self.projectile_manager.update()

        # Check if fleet is empty
        if not self.aliens:
            return False

        # Check if fleet needs to change direction
        change_direction = False
        for alien in self.aliens:
            if (alien.rect.right >= self.screen_width and self.direction > 0) or (
                alien.rect.left <= 0 and self.direction < 0
            ):
                change_direction = True
                break

        # Move aliens down and change direction if needed
        if change_direction:
            self.direction *= -1
            for alien in self.aliens:
                alien.rect.y += ALIEN_V_STEP

        # Move aliens horizontally
        for alien in self.aliens:
            alien.rect.x += self.speed * self.direction

        # Check if any alien reached the bottom
        for alien in self.aliens:
            if alien.rect.bottom >= SCREEN_HEIGHT:
                return True

        # Random alien firing
        self._random_fire()

        return False

    def draw(self, surface: pygame.Surface) -> None:
        """Draw all aliens and their projectiles.

        Args:
            surface: Pygame surface to draw on

        Returns:
            None
        """
        # Draw all aliens
        for alien in self.aliens:
            alien.draw(surface)

        # Draw projectiles
        self.projectile_manager.draw(surface)

    def _random_fire(self) -> None:
        """Randomly select aliens to fire projectiles.

        Returns:
            None
        """
        # Only bottom-row aliens can fire
        bottom_aliens = self._get_bottom_row_aliens()

        if not bottom_aliens:
            return

        # Each alien has a small chance to fire each frame
        for alien in bottom_aliens:
            if random.random() < self.fire_rate:
                projectile_fired = self.projectile_manager.fire(
                    alien.rect.centerx, alien.rect.bottom, from_alien=True
                )

                # Play sound if projectile was fired
                if projectile_fired:
                    self.sound_manager.play("alien_shoot")

    def _get_bottom_row_aliens(self) -> List[Alien]:
        """Get the bottom-most alien in each column.

        Returns:
            List[Alien]: List of bottom-most aliens
        """
        bottom_aliens: Dict[int, Alien] = {}

        # Find the bottom-most alien in each column
        for alien in self.aliens:
            col = alien.rect.centerx
            if (
                col not in bottom_aliens
                or alien.rect.bottom > bottom_aliens[col].rect.bottom
            ):
                bottom_aliens[col] = alien

        return list(bottom_aliens.values())

    def check_collision(self, rect: pygame.Rect) -> Optional[Alien]:
        """Check if a rectangle (projectile) collides with any alien.

        Args:
            rect: Rectangle to check for collision

        Returns:
            Optional[Alien]: The alien that was hit, or None if no collision
        """
        for alien in self.aliens[:]:  # Use a copy to safely remove during iteration
            if rect.colliderect(alien.rect):
                self.aliens.remove(alien)
                return alien
        return None

    def is_empty(self) -> bool:
        """Check if all aliens have been destroyed.

        Returns:
            bool: True if no aliens remain, False otherwise
        """
        return len(self.aliens) == 0

    def reached_bottom(self) -> bool:
        """Check if any alien has reached the bottom of the screen.

        Returns:
            bool: True if any alien has reached the bottom, False otherwise
        """
        for alien in self.aliens:
            if alien.rect.bottom >= SCREEN_HEIGHT:
                return True
        return False

    def increase_level(self, level: int) -> None:
        """Increase the difficulty based on the level.

        Args:
            level: Current game level

        Returns:
            None
        """
        self.level = level

        # Calculate speed multiplier (capped at maximum)
        speed_multiplier = 1.0 + (LEVEL_SPEED_INCREASE * (level - 1))
        speed_multiplier = min(speed_multiplier, MAX_LEVEL_SPEED_MULTIPLIER)

        # Calculate fire rate multiplier (capped at maximum)
        fire_rate_multiplier = 1.0 + (LEVEL_FIRE_RATE_INCREASE * (level - 1))
        fire_rate_multiplier = min(fire_rate_multiplier, MAX_LEVEL_FIRE_RATE_MULTIPLIER)

        # Apply multipliers
        self.speed = self.base_speed * speed_multiplier
        self.fire_rate = self.base_fire_rate * fire_rate_multiplier

        # Create a new fleet with increased difficulty
        self.aliens = []
        self._create_fleet()

    def reset(self, screen_width: int, level: int = 1) -> None:
        """Reset the alien fleet to its initial state.

        Args:
            screen_width: Width of the game screen
            level: Current game level (default: 1)

        Returns:
            None
        """
        self.screen_width = screen_width
        self.aliens.clear()
        self.direction = 1
        self.base_speed = ALIEN_H_SPEED
        self.speed = self.base_speed
        self.base_fire_rate = ALIEN_FIRE_RATE
        self.fire_rate = self.base_fire_rate
        self.level = level
        self.projectile_manager = ProjectileManager()
        self._create_fleet()
