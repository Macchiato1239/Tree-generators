import pygame
class Tree:
    """Tree object"""
    def __init__(self, cord_x: int | float, cord_y: int | float) -> None :
        self.__cord_x = cord_x
        self.__cord_y = cord_y

    TREE_COLOR = (71, 179, 87)
    #Green
    TREE_HEIGHT = 30
    TREE_WIDTH = 20
    #Triangle vertices: [(x1, y1), (x2, y2), (x3, y3)]
    @property
    def cord_x(self) -> int | float:
        return self.__cord_x

    @property
    def cord_y(self) -> int | float:
        return self.__cord_y

    def draw(self, screen) -> pygame.Rect:
        """Render the tree to the screen"""
        tree_shape= [(self.__cord_x, self.__cord_y-self.TREE_HEIGHT),
                     (self.__cord_x - self.TREE_WIDTH/2, self.__cord_y),
                     (self.__cord_x + self.TREE_WIDTH/2, self.__cord_y)]

        tree_bounding_box = pygame.draw.polygon(screen, self.TREE_COLOR, tree_shape)
        return tree_bounding_box

