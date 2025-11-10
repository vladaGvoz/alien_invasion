import pygame
from pygame.sprite import Sprite

class Blaster(Sprite):
    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        # Load blaster image from settings
        self.image = pygame.image.load(self.settings.blaster_image).convert_alpha()
        self.image = pygame.transform.scale(self.image, (180, 40))  # adjust if needed

        self.rect = self.image.get_rect()

        # Start from ship position
        self.rect.midtop = ai_game.ship.rect.midtop

        self.y = float(self.rect.y)

    def update(self):
        self.y -= self.settings.blaster_speed
        self.rect.y = self.y

    def draw_blaster(self):
        self.screen.blit(self.image, self.rect)
