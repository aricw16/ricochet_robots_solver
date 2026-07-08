import randomizer as r
from board import Board
from state import State
from bfs import bfs
from astar import astar
from utils import NORTH, EAST, SOUTH, WEST, RED, BLUE, GREEN, YELLOW

DIRECTION_NAMES = {NORTH: "North", SOUTH: "South", EAST: "East", WEST: "West"}
ROBOT_NAMES = ["Red", "Blue", "Green", "Yellow", "Silver"]

board = Board()
robots = r.random_robots()
target_robot, target_posn = r.random_target(robots)
target_posn = (3,7)
target_robot = RED
robots = ((14, 10), (2, 12), (1, 4), (7, 2), (0, 2))
initial_state = State(robots, target_robot, target_posn)

print(f"Target: {ROBOT_NAMES[target_robot]} robot -> {target_posn}\n")
print(f"Starting positions: {robots}\n")

path = astar(board, initial_state)

if path is None:
    print("No solution found.")
elif len(path) == 1:
    print(f"Solved in {len(path)} move:")
    for robot_idx, direction in path:
        print(f" {ROBOT_NAMES[robot_idx]} -> {DIRECTION_NAMES[direction]}\n")
else:
    print(f"Solved in {len(path)} moves")
    for robot_idx, direction in path:
        print(f" {ROBOT_NAMES[robot_idx]} -> {DIRECTION_NAMES[direction]}\n")