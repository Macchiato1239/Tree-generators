from tree import Tree
import pygame
import math
class Lumberjack:
    MIN_DISTANCE = 20
    MAX_TREES = 150
    def __init__(self) -> None:
        self.__trees = []

    def _poisson(self, cord_x: int | float, cord_y: int | float) -> bool:
        """Check if trees are a minimum distance away from each other"""
        for i in self.__trees:
            if math.sqrt((i.cord_x - cord_x) ** 2 + (i.cord_y - cord_y) ** 2) < self.MIN_DISTANCE:
                return False
        return True

    def place_tree(self, cord_x: int | float, cord_y: int | float) -> Tree | None:
        """Create a new tree"""
        if len(self.__trees) >= self.MAX_TREES:
            return None
        if not self._poisson(cord_x, cord_y):
            return None
        placed_tree = Tree(cord_x, cord_y)
        self.__trees.append(placed_tree)
        return placed_tree


    def draw_tree(self, screen: pygame.Surface) -> None:
        """Render all the trees"""
        for tree in self.__trees:
            tree.draw(screen)