"""Explosion effects for Space Invaders game."""

from __future__ import annotations

from typing import List, Tuple

import pygame

from .config import COLORS


class Explosion:
    """Class representing an explosion animation effect."""

    def __init__(
        self, x: int, y: int, color: Tuple[int, int, int] = COLORS["YELLOW"]
    ) -> None:
        """Initialize a new explosion effect.

        Args:
            x: X-coordinate of the explosion center
            y: Y-coordinate of the explosion center
            color: RGB color tuple for the explosion particles

        Returns:
            None
        """
        self.x = x
        self.y = y
        self.color = color
        self.particles: List[Tuple[int, int, int, int, float, float]] = []
        self.lifetime = 30  # Frames the explosion lasts
        self.age = 0
        self.active = True
        # Create explosion particles
        self._create_particles()
        
    def _create_particles(self) -> None:
        """Create the explosion particles.

        Returns:
            None
        """
        import random
        # Create 20 particles with random velocities
        for _ in range(20):
            # Particle format: (x, y, size, max_size, x_vel, y_vel)
            size = random.randint(2, 5)
            particle = (
                self.x,
                self.y,
                size,
                size,
                random.uniform(-2.5, 2.5),  # x velocity
                random.uniform(-2.5, 2.5),  # y velocity
            )
            self.particles.append(particle)

    def update(self) -> bool:
        """Update the explosion animation.

        Returns:
            bool: True if the explosion is still active, False otherwise
        """
        if not self.active:
            return False
        # Update age
        self.age += 1
        if self.age >= self.lifetime:
            self.active = False
            return False
        # Update particles
        new_particles = []
        for x, y, size, max_size, x_vel, y_vel in self.particles:
            # Update position
            new_x = x + x_vel
            new_y = y + y_vel
            # Shrink particles over time
            new_size = max(0, size - (max_size / self.lifetime))
            
            if new_size > 0:
                new_particles.append((new_x, new_y, new_size, max_size, x_vel, y_vel))
        self.particles = new_particles
        return len(self.particles) > 0
        
    def draw(self, surface: pygame.Surface) -> None:
        """Draw the explosion on the given surface.

        Args:
            surface: Pygame surface to draw on

        Returns:
            None
        """
        if not self.active:
            return
        # Draw all particles
        for x, y, size, _, _, _ in self.particles:
            pygame.draw.circle(
                surface,
                self.color,
                (int(x), int(y)),
                int(size)
            )


class ExplosionManager:
    """Manager class for handling multiple explosions."""
    
    def __init__(self) -> None:
        """Initialize an explosion manager.

        Returns:
            None
        """
        self.explosions: List[Explosion] = []
        
    def create_explosion(self, x: int, y: int, 
                      color: Tuple[int, int, int] = COLORS["YELLOW"]) -> None:
        """Create a new explosion at the specified position.

        Args:
            x: X-coordinate of the explosion center
            y: Y-coordinate of the explosion center
            color: RGB color tuple for the explosion particles

        Returns:
            None
        """
        self.explosions.append(Explosion(x, y, color))
        
    def update(self) -> None:
        """Update all explosions and remove inactive ones.

        Returns:
            None
        """
        # Update explosions and keep only active ones
        self.explosions = [exp for exp in self.explosions if exp.update()]
        
    def draw(self, surface: pygame.Surface) -> None:
        """Draw all explosions on the given surface.

        Args:
            surface: Pygame surface to draw on

        Returns:
            None
        """
        for explosion in self.explosions:
            explosion.draw(surface)
