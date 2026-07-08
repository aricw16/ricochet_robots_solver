import heapq
import time
import board 
from utils import NORTH, EAST, SOUTH, WEST

def heuristic(state):
    r, c = state.robots[state.target_robot]
    tr, tc = state.target_posn
    if (r, c) == (tr, tc):
        return 0
    if r == tr or c == tc:
        return 1
    return 2

# if wall in between target and robot return 2
def improved_heuristic(state, board): 
    r, c = state.robots[state.target_robot]
    tr, tc = state.target_posn

    if (r, c) == (tr, tc):
        return 0

    if r == tr:
        step = 1 if tc > c else -1
        for col in range(c, tc, step):
            if board.grid[r][col].has_wall(EAST if step == 1 else WEST):
                return 2
        return 1

    if c == tc:
        step = 1 if tr > r else -1
        for row in range(r, tr, step):
            if board.grid[row][c].has_wall(SOUTH if step == 1 else NORTH):
                return 2
        return 1

    return 2


def astar(board, initial_state):
    counter = 0  # tiebreaker since State isn't comparable
    h = heuristic(initial_state)
    heap = [(h, 0, counter, initial_state, [])]
    visited = {initial_state.robots}
    states_checked = 0
    last_report = time.time()

    while heap:
        f, g, _, state, path = heapq.heappop(heap)
        states_checked += 1

        now = time.time()
        if now - last_report >= 2:
            print(f"  [A*] states checked: {states_checked:,} | queue: {len(heap):,} | depth: {g}")
            last_report = now

        if state.win():
            return path

        for robot_idx, direction, new_state in state.get_successors(board):
            if new_state.robots not in visited:
                visited.add(new_state.robots)
                new_g = g + 1
                counter += 1
                heapq.heappush(heap, (new_g + heuristic(new_state), new_g, counter, new_state, path + [(robot_idx, direction)]))

    return None
