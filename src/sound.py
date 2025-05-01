"""Sound module for Space Invaders game."""

from __future__ import annotations

import os
from typing import Dict, Optional

import pygame

from .config import SOUND_DIR


class SoundManager:
    """Manager class for handling game sounds."""

    def __init__(self) -> None:
        """Initialize the sound manager.

        Returns:
            None
        """
        # Initialize pygame mixer
        pygame.mixer.init()
        
        # Dictionary to store loaded sounds
        self.sounds: Dict[str, Optional[pygame.mixer.Sound]] = {}
        
        # Load sounds
        self._load_sounds()
        
        # Set volume
        self.volume = 0.5
        self.set_volume(self.volume)
        
        # Mute state
        self.muted = False

    def _load_sounds(self) -> None:
        """Load all game sound effects.

        Returns:
            None
        """
        # Define sound file paths
        sound_files = {
            "player_shoot": "player_shoot.wav",
            "alien_shoot": "alien_shoot.wav",
            "explosion": "explosion.wav",
            "player_hit": "player_hit.wav",
            "game_over": "game_over.wav",
            "level_complete": "level_complete.wav",
        }
        
        # Create sounds directory if it doesn't exist
        os.makedirs(os.path.join(os.getcwd(), SOUND_DIR), exist_ok=True)
        
        # Load each sound
        for sound_name, sound_file in sound_files.items():
            sound_path = os.path.join(os.getcwd(), SOUND_DIR, sound_file)
            
            # Check if sound file exists
            if os.path.exists(sound_path):
                try:
                    self.sounds[sound_name] = pygame.mixer.Sound(sound_path)
                except pygame.error:
                    print(f"Warning: Could not load sound {sound_file}")
                    self.sounds[sound_name] = None
            else:
                # Create placeholder sound files if they don't exist
                self._create_placeholder_sound(sound_name, sound_path)
                try:
                    self.sounds[sound_name] = pygame.mixer.Sound(sound_path)
                except pygame.error:
                    print(f"Warning: Could not load sound {sound_file}")
                    self.sounds[sound_name] = None

    def _create_placeholder_sound(self, sound_name: str, sound_path: str) -> None:
        """Create a placeholder sound file if the actual sound file doesn't exist.

        Args:
            sound_name: Name of the sound
            sound_path: Path to save the sound file

        Returns:
            None
        """
        # Generate a simple beep sound as a placeholder
        import wave
        import struct
        
        # Different frequencies for different sounds
        frequencies = {
            "player_shoot": 440,  # A4
            "alien_shoot": 330,   # E4
            "explosion": 220,     # A3
            "player_hit": 880,    # A5
            "game_over": 110,     # A2
            "level_complete": 660, # E5
        }
        
        # Get frequency for this sound (default to 440Hz)
        frequency = frequencies.get(sound_name, 440)
        
        # Sound parameters
        duration = 0.2  # seconds
        sample_rate = 44100  # Hz
        amplitude = 32767 // 4  # Reduced volume
        
        # Generate samples
        num_samples = int(duration * sample_rate)
        samples = []
        
        for i in range(num_samples):
            t = i / sample_rate
            sample = amplitude * (
                0.5 * (
                    (1 if (t * frequency * 2) % 1 < 0.5 else -1)
                    + (1 if (t * frequency) % 1 < 0.5 else -1)
                )
            )
            samples.append(int(sample))
        
        # Create WAV file
        with wave.open(sound_path, "w") as wav_file:
            wav_file.setparams((1, 2, sample_rate, num_samples, "NONE", "not compressed"))
            packed_samples = struct.pack("h" * len(samples), *samples)
            wav_file.writeframes(packed_samples)

    def play(self, sound_name: str) -> None:
        """Play a sound effect.

        Args:
            sound_name: Name of the sound to play

        Returns:
            None
        """
        if self.muted:
            return
            
        sound = self.sounds.get(sound_name)
        if sound:
            sound.play()

    def set_volume(self, volume: float) -> None:
        """Set the volume for all sounds.

        Args:
            volume: Volume level (0.0 to 1.0)

        Returns:
            None
        """
        self.volume = max(0.0, min(1.0, volume))
        
        # Set volume for all sounds
        for sound in self.sounds.values():
            if sound:
                sound.set_volume(self.volume)

    def mute(self) -> None:
        """Mute all sounds.

        Returns:
            None
        """
        self.muted = True
        
        # Set volume to 0 for all sounds
        for sound in self.sounds.values():
            if sound:
                sound.set_volume(0.0)

    def unmute(self) -> None:
        """Unmute all sounds.

        Returns:
            None
        """
        self.muted = False
        
        # Restore volume for all sounds
        for sound in self.sounds.values():
            if sound:
                sound.set_volume(self.volume)

    def toggle_mute(self) -> bool:
        """Toggle mute state.

        Returns:
            bool: New mute state
        """
        if self.muted:
            self.unmute()
        else:
            self.mute()
            
        return self.muted
