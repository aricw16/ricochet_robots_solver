from cell import Cell
from utils import ALL_DIRECTIONS, NORTH, EAST, SOUTH, WEST, OPPOSITE, DELTA, BOARD_SIZE

class Board:
    def __init__(self):
        self.grid = [[Cell(r,c) for c in range(16)] for r in range(16)]
        self.target = None
        self._add_border_walls()
        
    def _add_border_walls(self):
        pass