from utils import NUM_ROBOTS
from utils import RED, YELLOW, GREEN, BLUE
import random


def random_robots():
    blocked = {(7,7),(7,8),(8,7),(8,8)} # these are the center squares 
    positions = []
    taken = set(blocked)
    while len(positions) < NUM_ROBOTS:
        r, c = random.randint(0, 15), random.randint(0, 15)
        if (r, c) not in taken:
            positions.append((r, c))
            taken.add((r, c))
    return tuple(positions)

def random_target(robots):
    colors = (RED, YELLOW, GREEN, BLUE)
    target_robot = random.choice(colors)
    blocked = {(7,7),(7,8),(8,7),(8,8)}
    taken = set(robots) | blocked
    while True:
        r, c = random.randint(0, 15), random.randint(0, 15)
        if (r, c) not in taken:
            return target_robot, (r, c)