from collections import deque
from env.env import play

decision_matrix = None


def find_nearest_target(agent_pos, target_positions):
    if not target_positions:
        return None, float('inf')

    nearest_target = None
    min_distance = float('inf')

    for target in target_positions:
        dist = euclidean_distance(agent_pos, target)
        if dist < min_distance:
            min_distance = dist
            nearest_target = target

    return nearest_target, min_distance


def euclidean_distance(pos1, pos2):
    return ((pos1[0] - pos2[0]) ** 2 + (pos1[1] - pos2[1]) ** 2) ** 0.5


def bfs_from_state(state, initial_value, decrement):
    global decision_matrix
    rows, cols = state.get_grid_size()
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    start_pos = state.get_agent_position()
    visited = [[False for _ in range(cols)] for _ in range(rows)]
    queue = deque()
    queue.append((start_pos[0], start_pos[1], initial_value))
    visited[start_pos[0]][start_pos[1]] = True
    while queue:
        r, c, value = queue.popleft()
        if decision_matrix[r][c] != -1:
            decision_matrix[r][c] -= value
        next_value = value - decrement
        if next_value <= 0:
            continue
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            if visited[nr][nc]:
                continue
            if decision_matrix[nr][nc] == -1:
                visited[nr][nc] = True
                continue
            visited[nr][nc] = True
            queue.append((nr, nc, next_value))


def bfs_decision(initial_state, initial_value, decrement):
    global decision_matrix
    rows, cols = initial_state.get_grid_size()
    decision_matrix = [[0 for _ in range(cols)] for _ in range(rows)]
    for pos in initial_state.get_rocks_positions():
        decision_matrix[pos[0]][pos[1]] = -1
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for start_pos in initial_state.get_targets_positions():
        visited = [[False for _ in range(cols)] for _ in range(rows)]
        queue = deque()
        queue.append((start_pos[0], start_pos[1], initial_value))
        visited[start_pos[0]][start_pos[1]] = True
        while queue:
            r, c, value = queue.popleft()
            if decision_matrix[r][c] != -1:
                decision_matrix[r][c] += value
            next_value = value - decrement
            if next_value <= 0:
                continue
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue
                if visited[nr][nc]:
                    continue
                if decision_matrix[nr][nc] == -1:
                    visited[nr][nc] = True
                    continue
                visited[nr][nc] = True
                queue.append((nr, nc, next_value))


def bfs_search(initial_state):
    global decision_matrix
    bfs_decision(initial_state, initial_value=100, decrement=2)

    for row in decision_matrix:
        print(row)

    target_pos = initial_state.get_targets_positions()

    path = []

    current_state = initial_state
    star_counter = 0
    while target_pos:

        successors = current_state.get_successors()
        possible_successors = []
        index = 0

        for target in target_pos:
            if (target[0], target[1]) == (current_state.get_agent_position()[0], current_state.get_agent_position()[1]):
                target_pos.remove(target)
                bfs_from_state(current_state, initial_value=100, decrement=2)
                for row in decision_matrix:
                    print(row)
                star_counter += 1
                print()
                print(star_counter)
                print()
                break

        for action, cost, next_state in successors:
            if next_state.get_agent_position() == current_state.get_enemy_next_position() or next_state.get_agent_position() == current_state.get_enemy_position():
                index += 1
                print()
                print("enemy is around")
                print()
                continue

            row, col = next_state.get_agent_position()

            nearest_target, distance = find_nearest_target((row, col), target_pos)

            possible_successors.append((decision_matrix[row][col], -distance, row, col, index))
            index += 1

        next_best_state = max(possible_successors, key=lambda x: (x[0], x[1]))
        #
        test_counter = 0
        for successor in possible_successors:
            if successor[1] < decision_matrix[current_state.get_agent_position()[0]][
                current_state.get_agent_position()[1]]:
                test_counter += 1
        #
        if test_counter == len(successors):
            next_best_state = max(possible_successors, key=lambda x: (x[1]))

        for target in target_pos:
            for successor in possible_successors:
                if (target[0], target[1]) == (successor[2], successor[3]):
                    next_best_state = successor
                    break

        action, cost, next_state = successors[next_best_state[4]]
        current_state = next_state
        path.append(action)

    print(path)
    return path


if __name__ == "__main__":
    play('medium', bfs_search, delay=100)
