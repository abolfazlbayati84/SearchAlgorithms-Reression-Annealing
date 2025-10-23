from collections import deque

from env.env import play


def bfs_search(state):
    frontier = deque()
    frontier.append((state, []))
    visited = set()

    initial_visited_state = (state.get_agent_position(), frozenset(state.get_targets_positions()),
                             state.get_enemy_position())
    visited.add(initial_visited_state)

    while frontier:
        current_state, path = frontier.popleft()
        if current_state.is_collision_state():
            continue

        successors = current_state.get_successors()
        for action, cost, next_state in successors:
            if next_state.is_goal_state():
                print("Done")
                return path + [action]

            if next_state.is_collision_state():
                continue

            next_targets = frozenset(next_state.get_targets_positions())
            next_visited_state = (next_state.get_agent_position(), next_targets, next_state.get_enemy_position())
            if next_visited_state not in visited:
                visited.add(next_visited_state)
                frontier.append((next_state, path + [action]))

    return None


if __name__ == "__main__":
    play('medium', bfs_search, delay=100)
