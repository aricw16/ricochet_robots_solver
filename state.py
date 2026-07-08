from utils import NUM_ROBOTS, ALL_DIRECTIONS
import board

class State:
    def __init__(self, robots, target_robot, target_posn):
        self.robots = robots # tuple of 5 (row, col) tuples -- one for each robot
        self.target_robot = target_robot # index in tuple of which robot(s) must land at target
        self.target_posn = target_posn # (row, col)
    
    def win(self):
        return self.robots[self.target_robot] == self.target_posn
    
    def apply_move(self, board, robot_idx, direction):
        new_robots = board.move_robot(self.robots, robot_idx, direction)
        return State(new_robots, self.target_robot, self.target_posn)
    
    def get_successors(self, board):
        successors = []
        for robot_idx in range(len(self.robots)):
            for direction in ALL_DIRECTIONS:
                new_state = self.apply_move(board, robot_idx, direction)
                if new_state.robots != self.robots: #current robot actually moved in current direction
                    successors.append((robot_idx, direction, new_state))
        return successors
            