import pygame

class Window:
    """Rendering objects"""
    #RGB color coding
    BACKGROUND_COLOR = (255,255,255)
    WINDOW_WIDTH = 700
    WINDOW_HEIGHT = 500
    WINDOW_CAPTION = "Tree simulation"

    def __init__(self) -> None:
        self.__screen = pygame.display.set_mode((self.WINDOW_WIDTH, self.WINDOW_HEIGHT))

    @property
    def screen(self) -> pygame.Surface:
        return self.__screen

    def start(self) -> None:
        """Start the screen"""

        #Display caption
        pygame.display.set_caption(self.WINDOW_CAPTION)

        #Initiate the background color of the window
        self.__screen.fill(self.BACKGROUND_COLOR)

        #Update the screen
        pygame.display.flip()

    def update(self) -> None:
        """Push out the next frame"""
        pygame.display.flip()

    def clear(self) -> None:
        """Clear the screen"""
        self.__screen.fill(self.BACKGROUND_COLOR)




