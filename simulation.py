from window import Window
from lumberjack import Lumberjack
from tree import Tree
import pygame
import random
class Simulation:
    def __init__(self) -> None:
        pygame.init()
        self.__game_window = Window()
        self.__lumberjack = Lumberjack()
        self.__running = True
        self.__trees = []

    def start_loop(self) -> None:
        """Start the simulation"""
        self.__game_window.start()
        self.__game_window.update()
        self._loop()

    def _loop(self) -> None:
        """Main Simulation Loop, handle events"""
        while self.__running:
            self.__game_window.clear()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.__running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        self.__running = False
            self.random_placement()
            self.__lumberjack.draw_tree(self.__game_window.screen)
            self.__game_window.update()
        pygame.quit()

    def random_placement(self) -> Tree | None:
        """Randomly place tree on the screen while following Poisson principle"""
        cord_x = random.randint(0, self.__game_window.WINDOW_WIDTH)
        cord_y = random.randint(0,self.__game_window.WINDOW_HEIGHT)
        placed_tree = self.__lumberjack.place_tree(cord_x,cord_y)
        return placed_tree

