from collections import deque
import time

def bfs(board, initial_state):
    queue = deque([(initial_state, [])])
    visited = {initial_state.robots}
    states_checked = 0
    last_report = time.time()
    
    while queue:
        state, path = queue.popleft()
        states_checked += 1
        
        now = time.time()
        if now - last_report >= 5:
            print(f"  [BFS] states checked: {states_checked:,} | queue: {len(queue):,} | depth: {len(path)}")
            last_report = now
        if state.win():
            return path
        
        for robot_idx, direction, new_state in state.get_successors(board):
            if new_state.robots not in visited:
                visited.add(new_state.robots)
                queue.append((new_state, path + [(robot_idx, direction)]))
    
    return None