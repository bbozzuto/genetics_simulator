import pygame
import sys
from settings import Settings


class GeneticsGame:
    """This is the main class for playing the game with a UI"""

    def __init__(self):
        """Set the basic values for the game and screen"""
        pygame.init()
        self.settings = Settings()

        # set the overall display values
        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Genetics The Game: Dog Edition")

    def run_game(self):
        """start the main loop for the genetics game"""
        while True:
            # check for keyboard and mouse entries
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

            # redraw the screen with each loop through the system
            self.screen.fill(self.settings.bg_color)

            # make sure the most recent drawn version of the screen is visible
            pygame.display.flip()


if __name__ == '__main__':
    ai = GeneticsGame()
    ai.run_game()
