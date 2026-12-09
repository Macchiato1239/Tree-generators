from lumberjack import Lumberjack
from tree import Tree
import random
import math

class Cell:
    """The screen is divided into multiple cells for divide and conquer.
    Each cell handles the objects and events within it."""
    def __init__(self, x1: int | float, y1: int | float, x2: int | float, y2: int | float) -> None:
        self.__trees = []
        self.__x1 = x1
        self.__y1 = y1
        self.__x2 = x2
        self.__y2 = y2

    @property
    def trees(self) -> list[Tree]:
        return self.__trees

    @property
    def x1(self) -> int | float:
        return self.__x1

    @property
    def y1(self) -> int | float:
        return self.__y1

    @property
    def x2(self) -> int | float:
        return self.__x2

    @property
    def y2(self) -> int | float:
        return self.__y2


