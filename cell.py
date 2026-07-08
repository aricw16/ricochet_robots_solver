from utils import ALL_DIRECTIONS, NORTH, EAST, SOUTH, WEST

class Cell:
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self._walls = 0 #bitmask element
        
    def has_wall(self, direction) -> bool:
        return bool(self._walls & direction)

    def add_wall(self, direction) -> None:
        self._walls |= direction
    
        
            