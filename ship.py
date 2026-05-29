import pygame
from pygame.sprite import Sprite

class Ship(Sprite):
    """A class to manage the ship"""
    def __init__(self, ai2_game):
        """Initialize the ship and set its starting position"""
        super().__init__()
        self.screen = ai2_game.screen
        self.settings = ai2_game.settings
        self.screen_rect = ai2_game.screen.get_rect()
        self.image = pygame.image.load("images/PurpleSpaceShip_0.bmp")
        self.rect = self.image.get_rect()
        self.rect.midleft = self.screen_rect.midleft
        self.x = float(self.rect.x) # Guarda la posición real con decimales
        self.y = float(self.rect.y)

        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False

    def update(self):
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > self.screen_rect.left:
            self.x -= self.settings.ship_speed
        if self.moving_up and self.rect.top > self.screen_rect.top:
            self.y -= self.settings.ship_speed
        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.y += self.settings.ship_speed

        self.rect.x = self.x # Le dice a pygame donde dibujar la nave y convierte rect de float a int
        self.rect.y = self.y

    def blitme2(self):
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        """Center the ship on the left side of the screen"""
        self.rect.midleft = self.screen_rect.midleft
        self.y = float(self.rect.y)
        self.x = float(self.rect.x)