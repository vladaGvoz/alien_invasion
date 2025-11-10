import pygame
from pygame.sprite import Sprite

class Alien(Sprite):

    def __init__(self, ai_game):
        super().__init__()

        self.screen = ai_game.screen
        self.settings = ai_game.settings

        # --- Load your image (png or bmp) ---
        self.image = pygame.image.load('images/skull_in_a_ufo_spacecraft.png')

        # --- Scale it down to the right size ---
        self.image = pygame.transform.scale(self.image, (60, 60))  # same size as original bmp

        # --- For PNGs: keep transparency ---
        self.image = self.image.convert_alpha()

        # --- For BMPs (no transparency), use convert() instead ---
        # self.image = self.image.convert()

        # Get rect from scaled image
        self.rect = self.image.get_rect()

        # Start aliens near the top-left corner
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Store x position as float
        self.x = float(self.rect.x)

    def update(self):
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x

    def check_edges(self):
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)
