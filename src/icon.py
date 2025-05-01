"""Generate a game icon for Space Invaders."""

import os

import pygame

from .config import COLORS


def create_icon() -> pygame.Surface:
    """Create a simple icon for the game.

    Returns:
        pygame.Surface: The icon surface
    """
    # Create a 32x32 surface for the icon
    icon = pygame.Surface((32, 32))
    icon.fill(COLORS["BLACK"])

    # Draw a simple spaceship
    pygame.draw.rect(icon, COLORS["GREEN"], (12, 20, 8, 8))
    pygame.draw.rect(icon, COLORS["GREEN"], (8, 28, 16, 4))

    # Draw a simple alien
    pygame.draw.rect(icon, COLORS["RED"], (12, 4, 8, 8))
    pygame.draw.rect(icon, COLORS["RED"], (8, 12, 16, 4))
    pygame.draw.rect(icon, COLORS["RED"], (4, 8, 4, 8))
    pygame.draw.rect(icon, COLORS["RED"], (24, 8, 4, 8))

    return icon


def save_icon(path: str = None) -> None:
    """Save the icon to a file.

    Args:
        path: Path to save the icon to. If None, uses the default path.

    Returns:
        None
    """
    if path is None:
        path = os.path.join(os.getcwd(), "assets", "images", "icon.png")

    # Create the icon
    icon = create_icon()

    # Save it
    pygame.image.save(icon, path)


if __name__ == "__main__":
    pygame.init()
    save_icon()
    pygame.quit()
