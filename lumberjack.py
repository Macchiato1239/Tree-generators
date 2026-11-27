from tree import Tree
import pygame
class Lumberjack:
    def __init__(self) -> None:
        self.__trees = []
    def place_tree(self, cord_x: int | float, cord_y: int | float) -> Tree:
        '''Create a new tree'''
        placed_tree = Tree(cord_x, cord_y)
        self.__trees.append(placed_tree)
        return placed_tree

    def draw_tree(self, screen: pygame.Surface) -> None:
        '''Render all the trees'''
        for tree in self.__trees:
            tree.draw(screen)