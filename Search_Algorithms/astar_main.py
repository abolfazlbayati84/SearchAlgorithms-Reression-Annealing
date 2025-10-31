from unittest.util import sorted_list_difference

from env.env import play


def manhattan_distance(pos1, pos2):
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])


def target_heuristic(state, target):
    agent_pos = state.get_agent_position()
    manhattan = manhattan_distance(agent_pos, target)
    return manhattan


def find_path_to_target(state, target):

    sorted_list = [(target_heuristic(state, target), 0, state, [])]

    visited = []
    while len(sorted_list) > 0:
        # Sort and get best node
        sorted_list.sort(key=lambda x: x[0])
        cost_function, ground_cost, current_state, actions = sorted_list.pop(0)
        current_pos = current_state.get_agent_position()

        # Skip if visited
        if current_pos in visited:
            continue

        visited.append(current_pos)

        # Checks if target collected using get_targets_positions()
        targets = current_state.get_targets_positions()
        if target not in targets:
            return actions, current_state

        # Expand neighbors using get_successors()
        for action, step_cost, next_state in current_state.get_successors():
            next_pos = next_state.get_agent_position()

            # Skip invalid states using is_collision_state()
            if next_state.is_collision_state():
                continue

            if next_pos in visited:
                continue

            # Calculate A* costs with better heuristic
            new_ground_cost = ground_cost + step_cost
            new_cost_function = new_ground_cost + target_heuristic(next_state, target)

            # Add to open list
            new_actions = []
            for action_item in actions:
                new_actions.append(action_item)
            new_actions.append(action)
            sorted_list.append((new_cost_function, new_ground_cost, next_state, new_actions))

    return [], state


def astar(state):

    all_actions = []

    while state.is_goal_state() == 0:

        # Get remaining targets using get_targets_positions()
        targets = state.get_targets_positions()

        current_pos = state.get_agent_position()
        nearest_target = min(targets, key=lambda t: ( manhattan_distance(current_pos, t)) )

        # Find path to target
        actions, new_state = find_path_to_target(state, nearest_target)

        # If no path to nearest, try all other targets
        if len(actions) == 0:
            for target in targets:
                if target != nearest_target:
                    actions, new_state = find_path_to_target(state, target)
                    if len(actions) > 0:
                        break

        # If still no path found, stop
        if len(actions) == 0:
            break

        # Add actions and update current state
        for action in actions: all_actions.append(action)
        state = new_state

    return all_actions

#attention please!!!
#I wrote all of these comments by myself(parham) and that is not gpts comments
if __name__ == "__main__":
    play('medium', astar, delay=100)