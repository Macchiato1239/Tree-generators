from window import Window
from lumberjack import Lumberjack
from tree import Tree
from cell import Cell
import pygame
import random
class Simulation:
    COLUMN_COUNT = 4
    ROW_COUNT = 3
    def __init__(self) -> None:
        pygame.init()
        self.__game_window = Window()
        self.__lumberjack = Lumberjack()
        self.__running = True
        self.__cells = []

    def start_loop(self) -> None:
        """Start the simulation"""
        self.__game_window.start()
        self.__game_window.update()
        self._cell_assignment()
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
            self._random_placement()
            self.__lumberjack.draw_tree(self.__game_window.screen)
            self.__game_window.update()
        pygame.quit()

    def _cell_assignment(self) -> None:
        cell_width=self.__game_window.WINDOW_WIDTH/self.COLUMN_COUNT
        cell_height=self.__game_window.WINDOW_HEIGHT/self.ROW_COUNT
        for i in range(self.ROW_COUNT):
            row=[]
            y1=cell_height*i
            y2=cell_height*(i+1)
            for cell in range(self.COLUMN_COUNT):
                x1=cell_width*cell
                x2=cell_width*(cell+1)
                cell=Cell(x1, y1, x2, y2)
                row.append(cell)
            self.__cells.append(row)

    def find_parent_cell(self, cord_x: int | float, cord_y: int | float) -> tuple[int, int]:
        for a in range(len(self.__cells)):
            for i,v in enumerate(self.__cells[a]):
                if v.x1<=cord_x<=v.x2 and v.y1<=cord_y<=v.y2:
                    return a, i

    def _random_placement(self) -> Tree | None:
        """Randomly place tree on the screen while following Poisson principle"""
        cord_x = random.randint(0, self.__game_window.WINDOW_WIDTH)
        cord_y = random.randint(0,self.__game_window.WINDOW_HEIGHT)

        row_index, column_index = self.find_parent_cell(cord_x, cord_y)
        cell = self.__cells[row_index][column_index]
        neighboring_trees = []
        for row_offset in (-1, 0, 1):
            for column_offset in (-1, 0, 1):
                neighbor_row = row_index + row_offset
                neighbor_column = column_index + column_offset
                if (0 <= neighbor_row < len(self.__cells)
                        and 0 <= neighbor_column < len(self.__cells[neighbor_row])):
                    neighboring_trees.extend(self.__cells[neighbor_row][neighbor_column].trees)

        placed_tree = self.__lumberjack.place_tree(cord_x,cord_y, neighboring_trees)
        if placed_tree:
            cell.trees.append(placed_tree)
            return placed_tree
        else:
            return None
