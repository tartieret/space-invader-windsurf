"""Player module for Space Invaders game."""

from __future__ import annotations

import pygame

from .config import COLORS, PLAYER_LIVES, PLAYER_SIZE, PLAYER_SPEED
from .projectile import ProjectileManager, WeaponType
from .sound import SoundManager


class Player:
    """Player class representing the spaceship controlled by the player."""

    def __init__(self, x: int, y: int) -> None:
        """Initialize the player ship.

        Args:
            x: Initial x position
            y: Initial y position

        Returns:
            None
        """
        self.rect = pygame.Rect(x, y, PLAYER_SIZE[0], PLAYER_SIZE[1])
        self.speed = PLAYER_SPEED
        self.lives = PLAYER_LIVES
        self.color = COLORS["GREEN"]  # Temporary color until we have sprites
        self.is_moving_left = False
        self.is_moving_right = False
        self.is_shooting = False
        self.projectile_manager = ProjectileManager()
        self.sound_manager = SoundManager()
        self.current_weapon = WeaponType.STANDARD
        self.weapon_names = {
            WeaponType.STANDARD: "Standard",
            WeaponType.DOUBLE: "Double",
            WeaponType.TRIPLE: "Triple",
            WeaponType.LASER: "Laser",
            WeaponType.BOMB: "Bomb"
        }

    def update(self, screen_width: int) -> None:
        """Update the player position based on input and screen boundaries.

        Args:
            screen_width: Width of the game screen for boundary checking

        Returns:
            None
        """
        # Move the player based on input state
        if self.is_moving_left:
            self.rect.x -= self.speed
        if self.is_moving_right:
            self.rect.x += self.speed

        # Clamp the player position to screen boundaries
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > screen_width:
            self.rect.right = screen_width

        # Handle shooting
        if self.is_shooting:
            self.shoot()

        # Update projectiles
        self.projectile_manager.update()

    def draw(self, surface: pygame.Surface) -> None:
        """Draw the player ship on the given surface.

        Args:
            surface: Pygame surface to draw on

        Returns:
            None
        """
        pygame.draw.rect(surface, self.color, self.rect)
        # Draw a small triangle on top to make it look more like a ship
        pygame.draw.polygon(
            surface,
            self.color,
            [
                (self.rect.left + self.rect.width // 2, self.rect.top - 10),
                (self.rect.left, self.rect.top),
                (self.rect.right, self.rect.top),
            ],
        )

        # Draw projectiles
        self.projectile_manager.draw(surface)

    def handle_keydown(self, key: int) -> None:
        """Handle key press events.

        Args:
            key: Pygame key constant

        Returns:
            None
        """
        if key == pygame.K_LEFT:
            self.is_moving_left = True
        elif key == pygame.K_RIGHT:
            self.is_moving_right = True
        elif key == pygame.K_SPACE:
            self.is_shooting = True
            self.shoot()
        elif key == pygame.K_TAB:
            self.cycle_weapon()

    def handle_keyup(self, key: int) -> None:
        """Handle key release events.

        Args:
            key: Pygame key constant

        Returns:
            None
        """
        if key == pygame.K_LEFT:
            self.is_moving_left = False
        elif key == pygame.K_RIGHT:
            self.is_moving_right = False
        elif key == pygame.K_SPACE:
            self.is_shooting = False

    def shoot(self) -> bool:
        """Fire a projectile from the player's position.

        Returns:
            bool: True if a projectile was fired, False if on cooldown
        """
        # Fire from the middle-top of the player ship
        x = self.rect.centerx
        y = self.rect.top
        projectile_fired = self.projectile_manager.fire(
            x, y, from_alien=False, weapon_type=self.current_weapon
        )
        
        # Play sound if projectile was fired
        if projectile_fired:
            self.sound_manager.play("player_shoot")
            
        return projectile_fired
        
    def cycle_weapon(self) -> None:
        """Cycle to the next weapon type.
        
        Returns:
            None
        """
        weapon_types = list(WeaponType)
        current_index = weapon_types.index(self.current_weapon)
        next_index = (current_index + 1) % len(weapon_types)
        self.current_weapon = weapon_types[next_index]
        print(f"Switched to {self.weapon_names[self.current_weapon]} weapon")
        
    def get_current_weapon_name(self) -> str:
        """Get the name of the current weapon.
        
        Returns:
            str: Name of the current weapon
        """
        return self.weapon_names[self.current_weapon]
    def reset(self, x: int, y: int) -> None:
        """Reset the player to initial state.

        Args:
            x: Initial x position
            y: Initial y position

        Returns:
            None
        """
        self.rect.x = x
        self.rect.y = y
        self.is_moving_left = False
        self.is_moving_right = False
        self.is_shooting = False
        self.projectile_manager.clear()
