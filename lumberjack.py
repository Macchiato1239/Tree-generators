from tree import Tree
import pygame
import math
class Lumberjack:
    MIN_DISTANCE = 20
    MAX_TREES = 400
    def __init__(self) -> None:
        self.__too_close_counter = 0
        self.__trees=[]
    def _poisson(self, cord_x: int | float, cord_y: int | float, trees: list[Tree]) -> bool:
        """Check if trees are a minimum distance away from each other"""
        for i in trees:
            if math.sqrt((i.cord_x - cord_x) ** 2 + (i.cord_y - cord_y) ** 2) < self.MIN_DISTANCE:
                return False
        return True

    def place_tree(self, cord_x: int | float, cord_y: int | float, trees: list[Tree]) -> Tree | None:
        """Create a new tree"""
        if len(self.__trees) >= self.MAX_TREES:
            return None
        if not self._poisson(cord_x, cord_y, trees):
            self.__too_close_counter += 1
            print(f"{self.__too_close_counter} too close")
            return None
        placed_tree = Tree(cord_x, cord_y)
        self.__trees.append(placed_tree)
        return placed_tree


    def draw_tree(self, screen: pygame.Surface) -> None:
        """Render all the trees"""
        for tree in self.__trees:
            tree.draw(screen)
