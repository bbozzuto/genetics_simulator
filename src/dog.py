import pygame

class Dog:
    def __init__(self, ai_game):
        """Initialize the screen and set the starting position"""
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        """Load the dog image and get it rect"""
        self.image = pygame.image.load('sprites/ash.png')
        self.rect = self.image.get_rect()