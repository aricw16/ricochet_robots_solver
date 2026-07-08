from cell import Cell
from utils import ALL_DIRECTIONS, NORTH, EAST, SOUTH, WEST, OPPOSITE, DELTA, BOARD_SIZE

class Board:
    def __init__(self):
        self.grid = [[Cell(r,c) for c in range(16)] for r in range(16)]
        self.target = None
        self._add_border_walls()
        self._add_interior_walls()

    def _add_interior_walls(self):
        # the center 2x2 square in the board
        for i in [7, 8]:
            self.add_wall(7, i, NORTH)
            self.add_wall(8, i, SOUTH)
            self.add_wall(i, 7, WEST)
            self.add_wall(i, 8, EAST)

        # interior walls as (row, col, direction) one call handles both 
        # sides -- can make this random as well for the game state
        walls = [
            (1, 2, SOUTH),
            (1, 11, EAST),
            (2, 5, NORTH),
            (3, 14, SOUTH),
            (4, 3, WEST),
            (5, 9, NORTH),
            (6, 0, SOUTH), 
            (7, 3, SOUTH),
            (9, 6, EAST),
            (10, 12, NORTH),
            (11, 1, WEST),
            (12, 8, SOUTH),
            (13, 4, EAST),
            (14, 10, NORTH),
        ]
        for r, c, d in walls:
            self.add_wall(r, c, d)

        
    def add_wall(self, r, c, direction):
        self.grid[r][c].add_wall(direction)
        dr, dc = DELTA[direction]
        opp_row, opp_col = r + dr, c + dc
        if 0 <= opp_row < BOARD_SIZE and 0 <= opp_col < BOARD_SIZE:
            self.grid[opp_row][opp_col].add_wall(OPPOSITE[direction])
            
    def _add_border_walls(self):
        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                if r == 0:
                    self.add_wall(r, c, NORTH)
                elif r == BOARD_SIZE - 1:
                    self.add_wall(r, c, SOUTH)
                if c == 0:
                    self.add_wall(r, c, WEST)
                elif c == BOARD_SIZE - 1:
                    self.add_wall(r, c, EAST)
                    
    def move_robot(self, robots, robot_idx, direction):
        r, c = robots[robot_idx]
        dr, dc = DELTA[direction]
        
        while True:
            if self.grid[r][c].has_wall(direction):
                break
            nr, nc = r + dr, c + dc
            blocked = False
            for i, pos in enumerate(robots):
                if i != robot_idx and pos == (nr, nc):
                    blocked = True
                    break
            if blocked:
                break
            r, c = nr, nc
        new_robots = list(robots)
        new_robots[robot_idx] = (r, c)
        return tuple(new_robots)
        
                    
                    
        
        