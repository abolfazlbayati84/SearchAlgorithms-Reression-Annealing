from env.env import play


def dfs(state, limit, path, visited):
    current = (
        state.get_agent_position(),
        frozenset(state.get_targets_positions()),
        state.get_enemy_position(),
    )

    if state.is_collision_state():
        return None

    if state.is_goal_state():
        return path

    if limit == 0:
        return None

    if current in visited:
        return None

    visited.add(current)
    for action, cost, next_state in state.get_successors():
        result = dfs(next_state, limit - 1, path + [action], visited)
        if result is not None:
            return result

    return None


def ids(state):
    limit = 0
    while True:
        visited = set()
        result = dfs(state, limit, [], visited)
        if result is not None:
            return result
        limit += 1


if __name__ == "__main__":
    play('easy', ids, delay=10000)
