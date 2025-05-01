"""Projectile module for Space Invaders game."""

from __future__ import annotations

from enum import Enum, auto
from typing import List, Optional, Tuple

import pygame

from .config import COLORS, PROJECTILE_SIZE, PROJECTILE_SPEED


class WeaponType(Enum):
    """Enum for different weapon types."""
    STANDARD = auto()  # Standard single shot
    DOUBLE = auto()    # Double shot (side by side)
    TRIPLE = auto()    # Triple shot (spread pattern)
    LASER = auto()     # Laser beam (faster and thinner)
    BOMB = auto()      # Explosive projectile (larger impact area)


class Projectile:
    """Class representing a projectile (bullet) in the game."""

    def __init__(
        self,
        x: int,
        y: int,
        from_alien: bool = False,
        color: Optional[Tuple[int, int, int]] = None,
        weapon_type: WeaponType = WeaponType.STANDARD,
        damage: int = 1,
        speed_multiplier: float = 1.0,
        size_multiplier: float = 1.0,
    ) -> None:
        """Initialize a new projectile.

        Args:
            x: X-coordinate of projectile's starting position
            y: Y-coordinate of projectile's starting position
            from_alien: True if from alien, False if from player (False)
            color: RGB color tuple for the projectile
                Defaults to green for player, red for alien
            weapon_type: Type of weapon that fired this projectile
            damage: Amount of damage this projectile deals
            speed_multiplier: Multiplier for projectile speed
            size_multiplier: Multiplier for projectile size

        Returns:
            None
        """
        # Set weapon properties
        self.weapon_type = weapon_type
        self.damage = damage
        self.from_alien = from_alien
        # Adjust size based on weapon type and multiplier
        width, height = PROJECTILE_SIZE
        if weapon_type == WeaponType.LASER:
            width = max(2, int(width * 0.5))  # Thinner
            height = int(height * 1.5)  # Longer
        elif weapon_type == WeaponType.BOMB:
            width = int(width * 1.5)  # Wider
            height = int(height * 1.5)  # Taller
            
        # Apply size multiplier
        width = int(width * size_multiplier)
        height = int(height * size_multiplier)
        # Create a rectangle for the projectile at the specified position
        x_pos = x - width // 2
        self.rect = pygame.Rect(x_pos, y, width, height)
        
        # Set properties based on direction and weapon type
        base_speed = -PROJECTILE_SPEED if not from_alien else PROJECTILE_SPEED
        # Adjust speed based on weapon type
        if weapon_type == WeaponType.LASER:
            base_speed *= 1.5  # Faster
        elif weapon_type == WeaponType.BOMB:
            base_speed *= 0.8  # Slower
            
        # Apply speed multiplier
        self.speed = base_speed * speed_multiplier
        # Set color based on weapon type and who fired
        if color is None:
            if from_alien:
                self.color = COLORS["RED"]
            else:
                if weapon_type == WeaponType.STANDARD:
                    self.color = COLORS["GREEN"]
                elif weapon_type == WeaponType.DOUBLE or weapon_type == WeaponType.TRIPLE:
                    self.color = COLORS["CYAN"]
                elif weapon_type == WeaponType.LASER:
                    self.color = COLORS["BLUE"]
                elif weapon_type == WeaponType.BOMB:
                    self.color = COLORS["YELLOW"]
                else:
                    self.color = COLORS["GREEN"]
        else:
            self.color = color

    def update(self) -> bool:
        """Update the projectile position.

        Returns:
            bool: True if the projectile is still on screen, False if it should be removed
        """
        self.rect.y += self.speed

        # Return True if projectile is on screen, False if it's off-screen
        # TODO: Use screen height from config
        return 0 <= self.rect.y <= 600

    def draw(self, surface: pygame.Surface) -> None:
        """Draw the projectile on the given surface.

        Args:
            surface: Pygame surface to draw on

        Returns:
            None
        """
        if self.weapon_type == WeaponType.BOMB:
            # Draw circular bomb
            pygame.draw.circle(
                surface,
                self.color,
                self.rect.center,
                self.rect.width // 2
            )
            # Add a highlight
            pygame.draw.circle(
                surface,
                COLORS["WHITE"],
                (self.rect.centerx - self.rect.width // 4,
                 self.rect.centery - self.rect.height // 4),
                self.rect.width // 6
            )
        elif self.weapon_type == WeaponType.LASER:
            # Draw laser beam with glow effect
            # Main beam
            pygame.draw.rect(surface, self.color, self.rect)
            # Glow effect (slightly larger, more transparent)
            glow_rect = self.rect.inflate(4, 4)
            glow_color = list(self.color)
            glow_color = [min(255, c + 50) for c in glow_color]  # Lighter color
            glow_surface = pygame.Surface((glow_rect.width, glow_rect.height), pygame.SRCALPHA)
            pygame.draw.rect(glow_surface, (*glow_color, 128), glow_surface.get_rect())
            surface.blit(glow_surface, glow_rect)
        else:
            # Standard projectile
            pygame.draw.rect(surface, self.color, self.rect)


class ProjectileManager:
    """Manager class for handling multiple projectiles."""

    def __init__(self) -> None:
        """Initialize a projectile manager to handle multiple projectiles.

        Handles cooldown between shots and manages active projectiles.

        Returns:
            None
        """
        self.projectiles: List[Projectile] = []
        self.cooldown_timer: int = 0
        self.cooldown_duration: int = 15  # Frames between shots (at 60 FPS)

    def update(self) -> None:
        """Update all projectiles and remove those that are off-screen.

        Returns:
            None
        """
        # Update cooldown timer
        if self.cooldown_timer > 0:
            self.cooldown_timer -= 1

        # Update projectiles and remove those that are off-screen
        self.projectiles = [
            p for p in self.projectiles if p.update()
        ]

    def draw(self, surface: pygame.Surface) -> None:
        """Draw all projectiles.

        Args:
            surface: Pygame surface to draw on

        Returns:
            None
        """
        for projectile in self.projectiles:
            projectile.draw(surface)

    def set_weapon_type(self, weapon_type: WeaponType) -> None:
        """Set the current weapon type for the player.

        Args:
            weapon_type: The weapon type to set

        Returns:
            None
        """
        self.current_weapon_type = weapon_type

    def cycle_weapon(self) -> WeaponType:
        """Cycle to the next weapon type.

        Returns:
            WeaponType: The new weapon type
        """
        weapon_types = list(WeaponType)
        current_index = weapon_types.index(self.current_weapon_type)
        next_index = (current_index + 1) % len(weapon_types)
        self.current_weapon_type = weapon_types[next_index]
        return self.current_weapon_type

    def fire(self, x: int, y: int, from_alien: bool = False,
             weapon_type: Optional[WeaponType] = None) -> bool:
        """Create a new projectile based on the current weapon type.

        Args:
            x: X-coordinate to fire from
            y: Y-coordinate to fire from
            from_alien: True if fired by an alien, False if by player
            weapon_type: Override the current weapon type (used by aliens)

        Returns:
            bool: True if projectile was created, False if at max capacity
        """
        # Use specified weapon type or default to current (aliens always use STANDARD)
        actual_weapon_type = WeaponType.STANDARD if from_alien else (
            weapon_type or self.current_weapon_type
        )

        # Limit the number of projectiles (10 for player, 15 for aliens)
        max_projectiles = 15 if from_alien else 10
        current_count = sum(1 for p in self.projectiles if p.from_alien == from_alien)

        if current_count >= max_projectiles:
            return False

        # Create projectiles based on weapon type
        if actual_weapon_type == WeaponType.STANDARD or from_alien:
            # Single projectile
            self.projectiles.append(Projectile(
                x, y, from_alien, weapon_type=actual_weapon_type
            ))
        elif actual_weapon_type == WeaponType.DOUBLE:
            # Double projectile (side by side)
            self.projectiles.append(Projectile(
                x - 8, y, from_alien, weapon_type=actual_weapon_type
            ))
            self.projectiles.append(Projectile(
                x + 8, y, from_alien, weapon_type=actual_weapon_type
            ))
        elif actual_weapon_type == WeaponType.TRIPLE:
            # Triple projectile (spread pattern)
            self.projectiles.append(Projectile(
                x, y, from_alien, weapon_type=actual_weapon_type
            ))
            self.projectiles.append(Projectile(
                x - 10, y + 5, from_alien, weapon_type=actual_weapon_type
            ))
            self.projectiles.append(Projectile(
                x + 10, y + 5, from_alien, weapon_type=actual_weapon_type
            ))
        elif actual_weapon_type == WeaponType.LASER:
            # Laser beam (faster and thinner)
            self.projectiles.append(Projectile(
                x, y, from_alien, weapon_type=actual_weapon_type
            ))
        elif actual_weapon_type == WeaponType.BOMB:
            # Explosive projectile
            self.projectiles.append(Projectile(
                x, y, from_alien, weapon_type=actual_weapon_type, damage=3
            ))

        # Reset cooldown for player shots
        if not from_alien:
            self.cooldown_timer = self.cooldown_duration

        return True

    def get_player_projectiles(self) -> List[Projectile]:
        """Get all projectiles fired by the player.

        Returns:
            List[Projectile]: List of player projectiles
        """
        return [p for p in self.projectiles if not p.from_alien]

    def get_alien_projectiles(self) -> List[Projectile]:
        """Get all projectiles fired by aliens.

        Returns:
            List[Projectile]: List of alien projectiles
        """
        return [p for p in self.projectiles if p.from_alien]

    def clear(self) -> None:
        """Clear all projectiles.

        Returns:
            None
        """
        self.projectiles.clear()
        self.cooldown_timer = 0
