"""Barrier module for Space Invaders game."""

from __future__ import annotations

from typing import List

import pygame

from .config import BARRIER_BLOCK_SIZE, BARRIER_HEALTH, COLORS


class BarrierBlock:
    """Class representing a single block of a barrier."""

    def __init__(self, x: int, y: int) -> None:
        """Initialize a barrier block.

        Args:
            x: X-coordinate of the block
            y: Y-coordinate of the block

        Returns:
            None
        """
        self.rect = pygame.Rect(x, y, BARRIER_BLOCK_SIZE, BARRIER_BLOCK_SIZE)
        self.health = BARRIER_HEALTH
        self.active = True

    def damage(self, amount: int = 1) -> bool:
        """Apply damage to the barrier block.

        Args:
            amount: Amount of damage to apply

        Returns:
            bool: True if the block was destroyed, False otherwise
        """
        if not self.active:
            return False

        self.health -= amount
        if self.health <= 0:
            self.active = False
            return True
        return False

    def draw(self, surface: pygame.Surface) -> None:
        """Draw the barrier block on the given surface.

        Args:
            surface: Pygame surface to draw on

        Returns:
            None
        """
        if not self.active:
            return

        # Color based on health percentage
        health_percent = self.health / BARRIER_HEALTH
        if health_percent > 0.66:
            color = COLORS["GREEN"]
        elif health_percent > 0.33:
            color = COLORS["YELLOW"]
        else:
            color = COLORS["RED"]

        pygame.draw.rect(surface, color, self.rect)


class Barrier:
    """Class representing a barrier that protects the player."""

    def __init__(self, x: int, y: int) -> None:
        """Initialize a barrier.

        Args:
            x: X-coordinate of the barrier's center
            y: Y-coordinate of the barrier's top

        Returns:
            None
        """
        self.x = x
        self.y = y
        self.blocks: List[BarrierBlock] = []
        self.active = True
        self._create_barrier()

    def _create_barrier(self) -> None:
        """Create the barrier shape using blocks.

        Returns:
            None
        """
        # Barrier dimensions (in blocks)
        width = 8
        height = 6

        # Calculate top-left corner
        start_x = self.x - (width * BARRIER_BLOCK_SIZE) // 2
        start_y = self.y

        # Create the barrier shape (inverted U shape)
        for row in range(height):
            for col in range(width):
                # Skip corners to create rounded shape
                if (row == 0 and (col == 0 or col == width - 1)) or (
                    row == height - 1 and (col == 0 or col == width - 1)
                ):
                    continue

                # Create a gap at the bottom center
                if row >= height - 2 and col >= width // 3 and col < width * 2 // 3:
                    continue

                block_x = start_x + col * BARRIER_BLOCK_SIZE
                block_y = start_y + row * BARRIER_BLOCK_SIZE
                self.blocks.append(BarrierBlock(block_x, block_y))

    def check_collision(self, rect: pygame.Rect) -> bool:
        """Check if a rectangle collides with any active block in the barrier.

        Args:
            rect: Rectangle to check collision with

        Returns:
            bool: True if collision occurred, False otherwise
        """
        for block in self.blocks:
            if block.active and rect.colliderect(block.rect):
                block.damage()
                return True
        return False

    def update(self) -> None:
        """Update the barrier state.

        Returns:
            None
        """
        # Remove destroyed blocks
        self.blocks = [block for block in self.blocks if block.active]

        # Update active state
        self.active = len(self.blocks) > 0

    def draw(self, surface: pygame.Surface) -> None:
        """Draw the barrier on the given surface.

        Args:
            surface: Pygame surface to draw on

        Returns:
            None
        """
        for block in self.blocks:
            block.draw(surface)


class BarrierManager:
    """Manager class for handling multiple barriers."""

    def __init__(self, screen_width: int, screen_height: int) -> None:
        """Initialize the barrier manager.

        Args:
            screen_width: Width of the game screen
            screen_height: Height of the game screen

        Returns:
            None
        """
        self.barriers: List[Barrier] = []
        self.screen_width = screen_width
        self.screen_height = screen_height
        self._create_barriers()

    def _create_barriers(self) -> None:
        """Create the barriers at their initial positions.

        Returns:
            None
        """
        # Create 4 barriers evenly spaced across the screen
        barrier_count = 4
        spacing = self.screen_width // (barrier_count + 1)

        # Position barriers at about 70% of screen height
        y_position = int(self.screen_height * 0.7)

        for i in range(barrier_count):
            x_position = spacing * (i + 1)
            self.barriers.append(Barrier(x_position, y_position))

    def check_collision(self, rect: pygame.Rect) -> bool:
        """Check if a rectangle collides with any barrier.

        Args:
            rect: Rectangle to check collision with

        Returns:
            bool: True if collision occurred, False otherwise
        """
        for barrier in self.barriers:
            if barrier.check_collision(rect):
                return True
        return False

    def update(self) -> None:
        """Update all barriers.

        Returns:
            None
        """
        for barrier in self.barriers:
            barrier.update()

    def draw(self, surface: pygame.Surface) -> None:
        """Draw all barriers on the given surface.

        Args:
            surface: Pygame surface to draw on

        Returns:
            None
        """
        for barrier in self.barriers:
            barrier.draw(surface)

    def reset(self) -> None:
        """Reset all barriers to their initial state.

        Returns:
            None
        """
        self.barriers = []
        self._create_barriers()
