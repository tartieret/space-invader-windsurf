"""UI module for Space Invaders game."""

from __future__ import annotations

from typing import Dict, Optional, Tuple

import pygame

from .config import COLORS, SCREEN_WIDTH


class Button:
    """Class representing a clickable button in the UI."""

    def __init__(
        self,
        x: int,
        y: int,
        width: int,
        height: int,
        text: str,
        color: Tuple[int, int, int] = COLORS["WHITE"],
        hover_color: Tuple[int, int, int] = COLORS["GREEN"],
        text_color: Tuple[int, int, int] = COLORS["BLACK"],
        font_size: int = 32,
    ) -> None:
        """Initialize a button.

        Args:
            x: X-coordinate of the button's center
            y: Y-coordinate of the button's center
            width: Width of the button
            height: Height of the button
            text: Text to display on the button
            color: Color of the button (default: white)
            hover_color: Color of the button when hovered (default: green)
            text_color: Color of the text (default: black)
            font_size: Size of the font (default: 32)

        Returns:
            None
        """
        self.rect = pygame.Rect(0, 0, width, height)
        self.rect.center = (x, y)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.font = pygame.font.Font(None, font_size)
        self.is_hovered = False
        self.active = True

    def draw(self, surface: pygame.Surface) -> None:
        """Draw the button on the given surface.

        Args:
            surface: Pygame surface to draw on

        Returns:
            None
        """
        if not self.active:
            return

        # Draw button background
        current_color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(surface, current_color, self.rect)
        pygame.draw.rect(surface, COLORS["BLACK"], self.rect, 2)  # Border

        # Draw text
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def update(self, mouse_pos: Tuple[int, int]) -> None:
        """Update the button state based on mouse position.

        Args:
            mouse_pos: Current mouse position (x, y)

        Returns:
            None
        """
        if not self.active:
            return

        self.is_hovered = self.rect.collidepoint(mouse_pos)

    def check_click(self, mouse_pos: Tuple[int, int]) -> bool:
        """Check if the button was clicked.

        Args:
            mouse_pos: Current mouse position (x, y)

        Returns:
            bool: True if the button was clicked, False otherwise
        """
        if not self.active:
            return False

        return self.rect.collidepoint(mouse_pos)


class HUD:
    """Class for displaying the Heads-Up Display."""

    def __init__(self) -> None:
        """Initialize the HUD.

        Returns:
            None
        """
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)

    def draw(
        self,
        surface: pygame.Surface,
        score: int,
        high_score: int,
        lives: int,
        level: int,
        weapon_name: str = "Standard",
    ) -> None:
        """Draw the HUD on the given surface.

        Args:
            surface: Pygame surface to draw on
            score: Current score
            high_score: High score
            lives: Number of lives remaining
            level: Current level
            weapon_name: Name of the current weapon (default: "Standard")

        Returns:
            None
        """
        # Draw score
        score_text = self.font.render(f"Score: {score}", True, COLORS["WHITE"])
        surface.blit(score_text, (20, 20))

        # Draw high score
        high_score_text = self.font.render(
            f"High Score: {high_score}", True, COLORS["WHITE"]
        )
        high_score_x = SCREEN_WIDTH // 2 - high_score_text.get_width() // 2
        surface.blit(high_score_text, (high_score_x, 20))
        
        # Draw weapon type
        weapon_text = self.small_font.render(
            f"Weapon: {weapon_name} (TAB to change)", True, COLORS["CYAN"]
        )
        surface.blit(weapon_text, (20, 60))

        # Draw level
        level_text = self.font.render(f"Level: {level}", True, COLORS["WHITE"])
        level_x = SCREEN_WIDTH - level_text.get_width() - 20
        surface.blit(level_text, (level_x, 20))

        # Draw lives (moved down and right as requested)
        lives_text = self.font.render(f"Lives: {lives}", True, COLORS["WHITE"])
        surface.blit(lives_text, (20, 60))


class UIManager:
    """Manager class for handling UI elements."""

    def __init__(self, screen_width: int, screen_height: int) -> None:
        """Initialize the UI manager.

        Args:
            screen_width: Width of the game screen
            screen_height: Height of the game screen

        Returns:
            None
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.hud = HUD()
        self.buttons: Dict[str, Button] = {}
        self._create_menu_buttons()

    def _create_menu_buttons(self) -> None:
        """Create buttons for the main menu.

        Returns:
            None
        """
        center_x = self.screen_width // 2
        button_width = 200
        button_height = 50

        # Main menu buttons
        self.buttons["start"] = Button(
            center_x,
            self.screen_height // 2,
            button_width,
            button_height,
            "Start Game",
            COLORS["GREEN"],
            COLORS["YELLOW"],
            COLORS["BLACK"],
        )

        self.buttons["quit"] = Button(
            center_x,
            self.screen_height // 2 + 70,
            button_width,
            button_height,
            "Quit",
            COLORS["RED"],
            COLORS["YELLOW"],
            COLORS["BLACK"],
        )

        # Pause menu buttons
        self.buttons["resume"] = Button(
            center_x,
            self.screen_height // 2,
            button_width,
            button_height,
            "Resume",
            COLORS["GREEN"],
            COLORS["YELLOW"],
            COLORS["BLACK"],
        )

        self.buttons["menu"] = Button(
            center_x,
            self.screen_height // 2 + 70,
            button_width,
            button_height,
            "Main Menu",
            COLORS["BLUE"],
            COLORS["YELLOW"],
            COLORS["BLACK"],
        )

        # Game over buttons
        self.buttons["restart"] = Button(
            center_x,
            self.screen_height // 2 + 120,
            button_width,
            button_height,
            "Play Again",
            COLORS["GREEN"],
            COLORS["YELLOW"],
            COLORS["BLACK"],
        )

        # Set initial visibility
        for button in self.buttons.values():
            button.active = False

    def update(self, mouse_pos: Tuple[int, int]) -> None:
        """Update all UI elements.

        Args:
            mouse_pos: Current mouse position (x, y)

        Returns:
            None
        """
        for button in self.buttons.values():
            button.update(mouse_pos)

    def draw_menu(self, surface: pygame.Surface) -> None:
        """Draw the main menu UI.

        Args:
            surface: Pygame surface to draw on

        Returns:
            None
        """
        # Set button visibility
        self.buttons["start"].active = True
        self.buttons["quit"].active = True
        self.buttons["resume"].active = False
        self.buttons["menu"].active = False
        self.buttons["restart"].active = False

        # Draw title
        font = pygame.font.Font(None, 72)
        title_text = font.render("SPACE INVADERS", True, COLORS["WHITE"])
        title_x = self.screen_width // 2 - title_text.get_width() // 2
        title_y = self.screen_height // 4
        surface.blit(title_text, (title_x, title_y))

        # Draw buttons
        for button in self.buttons.values():
            button.draw(surface)

    def draw_pause(self, surface: pygame.Surface) -> None:
        """Draw the pause menu UI.

        Args:
            surface: Pygame surface to draw on

        Returns:
            None
        """
        # Set button visibility
        self.buttons["start"].active = False
        self.buttons["quit"].active = False
        self.buttons["resume"].active = True
        self.buttons["menu"].active = True
        self.buttons["restart"].active = False

        # Create semi-transparent overlay
        overlay = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))  # Black with alpha
        surface.blit(overlay, (0, 0))

        # Draw pause title
        font = pygame.font.Font(None, 72)
        pause_text = font.render("PAUSED", True, COLORS["WHITE"])
        pause_x = self.screen_width // 2 - pause_text.get_width() // 2
        pause_y = self.screen_height // 4
        surface.blit(pause_text, (pause_x, pause_y))

        # Draw buttons
        for button in self.buttons.values():
            button.draw(surface)

    def draw_game_over(
        self, surface: pygame.Surface, score: int, high_score: int
    ) -> None:
        """Draw the game over UI.

        Args:
            surface: Pygame surface to draw on
            score: Final score
            high_score: High score

        Returns:
            None
        """
        # Set button visibility
        self.buttons["start"].active = False
        self.buttons["quit"].active = True
        self.buttons["resume"].active = False
        self.buttons["menu"].active = True
        self.buttons["restart"].active = True

        # Create semi-transparent overlay
        overlay = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 192))  # Black with alpha
        surface.blit(overlay, (0, 0))

        # Draw game over title
        font = pygame.font.Font(None, 72)
        game_over_text = font.render("GAME OVER", True, COLORS["RED"])
        game_over_x = self.screen_width // 2 - game_over_text.get_width() // 2
        game_over_y = self.screen_height // 4
        surface.blit(game_over_text, (game_over_x, game_over_y))

        # Draw score information
        score_font = pygame.font.Font(None, 48)
        score_text = score_font.render(f"Your Score: {score}", True, COLORS["WHITE"])
        high_score_text = score_font.render(
            f"High Score: {high_score}", True, COLORS["WHITE"]
        )

        score_x = self.screen_width // 2 - score_text.get_width() // 2
        high_score_x = self.screen_width // 2 - high_score_text.get_width() // 2

        surface.blit(score_text, (score_x, self.screen_height // 3 + 20))
        surface.blit(high_score_text, (high_score_x, self.screen_height // 3 + 70))

        # Draw buttons
        for button in self.buttons.values():
            button.draw(surface)

    def draw_hud(
        self,
        surface: pygame.Surface,
        score: int,
        high_score: int,
        lives: int,
        level: int,
        weapon_name: str = "Standard",
    ) -> None:
        """Draw the HUD on the given surface.

        Args:
            surface: Pygame surface to draw on
            score: Current score
            high_score: High score
            lives: Number of lives remaining
            level: Current level
            weapon_name: Name of the current weapon (default: "Standard")

        Returns:
            None
        """
        self.hud.draw(surface, score, high_score, lives, level, weapon_name)

    def check_button_click(self, mouse_pos: Tuple[int, int]) -> Optional[str]:
        """Check if any button was clicked.

        Args:
            mouse_pos: Current mouse position (x, y)

        Returns:
            Optional[str]: Name of the clicked button, or None if no button was clicked
        """
        for name, button in self.buttons.items():
            if button.check_click(mouse_pos):
                return name
        return None

    def resize(self, screen_width: int, screen_height: int) -> None:
        """Handle window resize.

        Args:
            screen_width: New width of the game screen
            screen_height: New height of the game screen

        Returns:
            None
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        self._create_menu_buttons()  # Recreate buttons with new positions
