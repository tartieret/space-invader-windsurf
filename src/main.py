"""Main entry point for the Space Invaders game."""

from __future__ import annotations

import sys
from enum import Enum, auto
from typing import Optional

import pygame

from .alien import AlienFleet
from .barrier import BarrierManager
from .config import COLORS, FPS, SCREEN_HEIGHT, SCREEN_WIDTH, TITLE
from .explosion import ExplosionManager
from .highscore import HighScoreManager
from .icon import create_icon
from .player import Player
from .sound import SoundManager
from .ui import UIManager

# ProjectileManager is used through Player and AlienFleet classes


class GameState(Enum):
    """Enum for different game states."""
    MENU = auto()
    PLAYING = auto()
    PAUSED = auto()
    GAME_OVER = auto()


class Game:
    """Main game class that handles initialization and the game loop."""

    def __init__(self) -> None:
        """Initialize pygame, create the game window and set up game state.

        Args:
            None

        Returns:
            None
        """
        # Initialize pygame
        pygame.init()
        pygame.display.set_caption(TITLE)
        
        # Set the game icon
        pygame.display.set_icon(create_icon())

        # Create the game window (resizable)
        self.screen: pygame.Surface = pygame.display.set_mode(
            (SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE
        )
        self.clock: pygame.time.Clock = pygame.time.Clock()

        # Track window size
        self.screen_width: int = SCREEN_WIDTH
        self.screen_height: int = SCREEN_HEIGHT

        # Game state
        self.game_state: GameState = GameState.MENU
        self.running: bool = True

        # Create player (centered at bottom of screen)
        self.player: Player = Player(self.screen_width // 2, self.screen_height - 50)
        self.alien_fleet: AlienFleet = AlienFleet(self.screen_width)
        self.barrier_manager: BarrierManager = BarrierManager(
            self.screen_width, self.screen_height
        )
        self.sound_manager: SoundManager = SoundManager()
        self.explosion_manager: ExplosionManager = ExplosionManager()
        self.ui_manager: UIManager = UIManager(self.screen_width, self.screen_height)
        self.highscore_manager: HighScoreManager = HighScoreManager()
        self.score: int = 0
        self.level: int = 1
        self.high_score: int = self.highscore_manager.get_high_score()

        # Debug info
        self.font: pygame.font.Font = pygame.font.Font(None, 36)
        self.show_fps: bool = False  # Disable FPS display by default
        self.fps_text: Optional[pygame.Surface] = None

    def handle_events(self) -> bool:
        """Handle pygame events.

        Returns:
            bool: False if the game should quit, True otherwise
        """
        # Get current mouse position for UI updates
        mouse_pos = pygame.mouse.get_pos()
        self.ui_manager.update(mouse_pos)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.game_state == GameState.PLAYING:
                        self.game_state = GameState.PAUSED
                        self.sound_manager.play("pause")
                    elif self.game_state == GameState.PAUSED:
                        self.game_state = GameState.PLAYING
                        self.sound_manager.play("unpause")
                    elif self.game_state == GameState.GAME_OVER:
                        self.game_state = GameState.MENU

                if event.key == pygame.K_RETURN:
                    if self.game_state == GameState.MENU:
                        self.game_state = GameState.PLAYING
                        self.sound_manager.play("game_start")
                    elif self.game_state == GameState.GAME_OVER:
                        self.reset_game()
                        self.game_state = GameState.PLAYING

                # Mute/unmute sound with M key
                if event.key == pygame.K_m:
                    if self.sound_manager.muted:
                        self.sound_manager.unmute()
                    else:
                        self.sound_manager.mute()

                # Player controls
                if self.game_state == GameState.PLAYING:
                    self.player.handle_keydown(event.key)

            if event.type == pygame.KEYUP and self.game_state == GameState.PLAYING:
                self.player.handle_keyup(event.key)

            if event.type == pygame.VIDEORESIZE:
                self.handle_resize(event.w, event.h)
                
            # Handle mouse clicks for UI buttons
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:  # Left click
                button_clicked = self.ui_manager.check_button_click(event.pos)
                if button_clicked:
                    self._handle_button_click(button_clicked)

        return True

    def handle_resize(self, width: int, height: int) -> None:
        """Handle window resize.

        Args:
            width (int): New width of the window
            height (int): New height of the window

        Returns:
            None
        """
        self.screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
        self.screen_width = width
        self.screen_height = height

        # Update UI manager with new dimensions
        self.ui_manager.resize(width, height)

    def update(self) -> None:
        """Update game logic based on current state.

        Args:
            None

        Returns:
            None
        """
        # Update FPS display
        fps = int(self.clock.get_fps())
        self.fps_text = self.font.render(f"FPS: {fps}", True, COLORS["WHITE"])

        # Update game elements if game is active
        if self.game_state == GameState.PLAYING:
            # Update player
            self.player.update(self.screen_width)

            # Update alien fleet
            if self.alien_fleet.update():
                # Check if player has reached the bottom of the screen
                if self.alien_fleet.reached_bottom():
                    self.game_state = GameState.GAME_OVER
                    self.sound_manager.play("game_over")

            # Update explosions
            self.explosion_manager.update()

            # Update barriers
            self.barrier_manager.update()

            # Check if all aliens are destroyed
            if self.alien_fleet.is_empty():
                self.level += 1
                self.alien_fleet.increase_level(self.level)
                self.sound_manager.play("level_up")
                self.alien_fleet.reset(self.screen_width, self.level)

            # Check for collisions
            self.check_collisions()

            # Update high score
            if self.score > self.high_score:
                self.high_score = self.score
                self.highscore_manager.update(self.score)

    def render(self) -> None:
        """Render the game screen based on current state.

        Returns:
            None
        """
        # Fill the background
        self.screen.fill(COLORS["BLACK"])

        if self.game_state == GameState.PLAYING:
            # Draw game objects
            self.player.draw(self.screen)
            self.alien_fleet.draw(self.screen)
            self.barrier_manager.draw(self.screen)
            self.explosion_manager.draw(self.screen)

            # Draw HUD with current weapon
            self.ui_manager.draw_hud(
                self.screen,
                self.score,
                self.high_score,
                self.player.lives,
                self.level,
                self.player.get_current_weapon_name()
            )

        elif self.game_state == GameState.MENU:
            self._render_menu()
        elif self.game_state == GameState.PAUSED:
            self._render_pause()
        elif self.game_state == GameState.GAME_OVER:
            self._render_game_over()

        # Draw FPS counter in top-right corner
        if self.fps_text:
            self.screen.blit(self.fps_text, (self.screen_width - 100, 10))

        # Update the display
        pygame.display.flip()

    def _render_menu(self) -> None:
        """Render the main menu screen.

        Returns:
            None
        """
        # Use UI manager to draw menu
        self.ui_manager.draw_menu(self.screen)
        
    def _render_pause(self) -> None:
        """Render the pause screen overlay.

        Returns:
            None
        """
        # First render the game screen behind the pause overlay
        self.player.draw(self.screen)
        self.alien_fleet.draw(self.screen)
        self.barrier_manager.draw(self.screen)
        self.explosion_manager.draw(self.screen)
        
        # Draw pause overlay
        self.ui_manager.draw_pause(self.screen)

    def _render_game_over(self) -> None:
        """Render the game over screen.

        Returns:
            None
        """
        # Use UI manager to draw game over screen
        self.ui_manager.draw_game_over(self.screen, self.score, self.high_score)

    def reset_game(self) -> None:
        """Reset game state for a new game.

        Args:
            None

        Returns:
            None
        """
        self.player.reset(self.screen_width // 2, self.screen_height - 50)
        self.alien_fleet.reset(self.screen_width)
        self.barrier_manager.reset()
        self.explosion_manager = ExplosionManager()
        self.score = 0
        self.level = 1
        self.high_score = self.highscore_manager.get_high_score()

    def _handle_button_click(self, button_name: str) -> None:
        """Handle button clicks from the UI.

        Args:
            button_name: Name of the clicked button

        Returns:
            None
        """
        if button_name == "start":
            self.game_state = GameState.PLAYING
            self.sound_manager.play("game_start")
        elif button_name == "quit":
            self.running = False
        elif button_name == "resume":
            self.game_state = GameState.PLAYING
            self.sound_manager.play("unpause")
        elif button_name == "menu":
            self.game_state = GameState.MENU
        elif button_name == "restart":
            self.reset_game()
            self.game_state = GameState.PLAYING

    def check_collisions(self) -> None:
        """Check for collisions between game objects.

        Args:
            None

        Returns:
            None
        """
        # Check for collisions between player projectiles and aliens
        for projectile in self.player.projectile_manager.projectiles:
            # Check collision with barriers first
            if self.barrier_manager.check_collision(projectile.rect):
                projectile.active = False
                continue

            # Check collision with aliens
            hit_alien = self.alien_fleet.check_collision(projectile.rect)
            if hit_alien:
                # Add points based on alien type
                self.score += hit_alien.points

                # Mark projectile as inactive
                projectile.active = False

                # Create explosion effect at alien position
                self.explosion_manager.create_explosion(
                    hit_alien.rect.centerx,
                    hit_alien.rect.centery,
                    hit_alien.color
                )

                # Play explosion sound
                self.sound_manager.play("explosion")

        # Check for collisions between alien projectiles and game objects
        for projectile in self.alien_fleet.projectile_manager.projectiles:
            # Check collision with barriers first
            if self.barrier_manager.check_collision(projectile.rect):
                projectile.active = False
                continue

            # Check collision with player
            if projectile.rect.colliderect(self.player.rect):
                # Player hit by alien projectile
                self.player.lives -= 1
                projectile.active = False

                # Create explosion effect at hit position
                self.explosion_manager.create_explosion(
                    projectile.rect.centerx,
                    self.player.rect.top,
                    COLORS["RED"]
                )

                # Play hit sound
                self.sound_manager.play("player_hit")

                # Check for game over
                if self.player.lives <= 0:
                    self.game_state = GameState.GAME_OVER
                    self.sound_manager.play("game_over")

    def run(self) -> None:
        """Run the main game loop with fixed time step.

        Args:
            None

        Returns:
            None
        """
        # Variables for fixed time step
        previous_time = pygame.time.get_ticks()
        lag = 0.0
        ms_per_update = 1000.0 / FPS  # milliseconds per update

        while self.running:
            # Calculate elapsed time
            current_time = pygame.time.get_ticks()
            elapsed = current_time - previous_time
            previous_time = current_time
            lag += elapsed

            # Process input
            self.running = self.handle_events()

            # Fixed update step
            while lag >= ms_per_update:
                self.update()
                lag -= ms_per_update

            # Render at whatever FPS we can achieve
            self.render()

            # Cap the frame rate (this will sleep to maintain our target FPS)
            self.clock.tick(FPS)

def main() -> None:
    """Entry point for the game.

    Args:
        None

    Returns:
        None
    """
    game = Game()
    game.run()

    # Clean up pygame
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
