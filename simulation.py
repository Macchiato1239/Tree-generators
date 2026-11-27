from window import Window
from lumberjack import Lumberjack
import pygame
class Simulation:
    def __init__(self) -> None:
        pygame.init()
        self.__game_window = Window()
        self.__lumberjack = Lumberjack()
        self.__running = True
        self.__trees = []

    def start_loop(self) -> None:
        '''Start the simulation'''
        self.__game_window.start()
        self.__lumberjack.place_tree(200,200)
        self.__game_window.update()
        self._loop()

    def _loop(self) -> None:
        '''Main Loop'''
        while self.__running:
            self.__game_window.clear()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.__running = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        self.__running = False
            self.__lumberjack.draw_tree(self.__game_window.screen)
            self.__game_window.update()
        pygame.quit()
