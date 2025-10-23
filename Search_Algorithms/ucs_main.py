from heapq import heappush, heappop
from itertools import count
from env.env import *


def ucs(state):

    frontier = []
    counter = count()
    heappush(frontier, (0, next(counter), [], state))

    visited = {}

    while frontier:
        cost, _, actions, current_state = heappop(frontier)

        agent_pos = current_state.get_agent_position()
        remaining_targets = tuple(sorted(current_state.get_targets_positions()))

        if current_state.is_goal_state():
            return actions

        state_key = (agent_pos, remaining_targets)
        if state_key in visited and visited[state_key] <= cost:
            continue
        visited[state_key] = cost

        for move, step_cost, next_state in current_state.get_successors():
            next_agent_pos = next_state.get_agent_position()

            if next_state.is_bush_position(next_agent_pos):
                new_cost = cost + 5
                heappush(frontier, (new_cost, next(counter), actions + [move], next_state))
                continue

            if next_state.is_collision_state():
                continue

            new_cost = cost + 1
            heappush(frontier, (new_cost, next(counter), actions + [move], next_state))

    return []


if __name__ == "__main__":
    play('easy', ucs, delay=500)
