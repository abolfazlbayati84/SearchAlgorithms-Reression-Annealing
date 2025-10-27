from operator import truediv
from env.env import *


def euclidean_distance(pos1, pos2):
    return ((pos1[0] - pos2[0]) ** 2 + (pos1[1] - pos2[1]) ** 2) ** 0.5


def astar(state):
    actions = []
    rocks = state.get_rocks_positions()
    crowd_matrix = [[0 for _ in range(state.get_grid_size()[1])] for _ in range(state.get_grid_size()[0])]
    crowd_matrix[state.get_agent_position()[0]][state.get_agent_position()[1]] = 1
    g = 0

    x = state.get_targets_positions()
    target_list = []
    for i in x:
        target_list.append(
            [i, ((state.get_agent_position()[0] - i[0]) ** 2 + (state.get_agent_position()[1] - i[1]) ** 2) ** 0.5])
    target_list = sorted(target_list, key=lambda x: x[1])
    for i in target_list:
        i.pop(1)

    def heuristic(agent_pos, nearest_star):
        negative_penalty = 0
        if agent_pos[0] >= nearest_star[0] and agent_pos[1] >= nearest_star[1]:
            for i in rocks:
                if nearest_star[0] <= i[0] <= agent_pos[0] and nearest_star[1] <= i[1] <= agent_pos[1]:
                    negative_penalty += 100
        elif agent_pos[0] >= nearest_star[0] and agent_pos[1] <= nearest_star[1]:
            for i in rocks:
                if nearest_star[0] <= i[0] <= agent_pos[0] and agent_pos[1] <= i[1] <= nearest_star[1]:
                    negative_penalty += 100
        elif agent_pos[0] <= nearest_star[0] and agent_pos[1] <= nearest_star[1]:
            for i in rocks:
                if agent_pos[0] <= i[0] <= nearest_star[0] and agent_pos[1] <= i[1] <= nearest_star[1]:
                    negative_penalty += 100
        elif agent_pos[0] <= nearest_star[0] and agent_pos[1] >= nearest_star[1]:
            for i in rocks:
                if agent_pos[0] <= i[0] <= nearest_star[0] and nearest_star[1] <= i[1] <= agent_pos[1]:
                    negative_penalty += 100

        return ((agent_pos[0] - nearest_star[0]) ** 2 + (agent_pos[1] - nearest_star[1]) ** 2) ** 0.5 + negative_penalty

    def cost_function(position, nearest_star, field_cost):
        return g + 0.1 * field_cost + heuristic(position, nearest_star) + crowd_matrix[position[0]][position[1]]

    def enemy_collision(position):
        if state.get_enemy_next_position() == position:
            return True
        else:
            return False

    def router():
        possible_moves = state.get_successors()
        new_list = []
        for i in possible_moves:
            if i[0] == "L" and enemy_collision((state.get_agent_position()[0], state.get_agent_position()[1] - 1)) == 0:
                new_list.append([i[0], cost_function((state.get_agent_position()[0], state.get_agent_position()[1] - 1),
                                                     target_list[0][0], i[2].get_terrain_cost(
                        (state.get_agent_position()[0], state.get_agent_position()[1] - 1))), i[2]])
            elif i[0] == "U" and enemy_collision((state.get_agent_position()[0] - 1, state.get_agent_position()[1])) == 0:
                new_list.append([i[0], cost_function((state.get_agent_position()[0] - 1, state.get_agent_position()[1]),
                                                     target_list[0][0], i[2].get_terrain_cost(
                        (state.get_agent_position()[0] - 1, state.get_agent_position()[1]))), i[2]])
            elif i[0] == "R" and enemy_collision((state.get_agent_position()[0], state.get_agent_position()[1] + 1)) == 0:
                new_list.append([i[0], cost_function((state.get_agent_position()[0], state.get_agent_position()[1] + 1),
                                                     target_list[0][0], i[2].get_terrain_cost(
                        (state.get_agent_position()[0], state.get_agent_position()[1] + 1))), i[2]])
            elif i[0] == "D" and enemy_collision((state.get_agent_position()[0] + 1,state.get_agent_position()[1])) == 0:
                new_list.append([i[0], cost_function((state.get_agent_position()[0] + 1, state.get_agent_position()[1]),
                                                     target_list[0][0], i[2].get_terrain_cost(
                        (state.get_agent_position()[0] + 1, state.get_agent_position()[1]))), i[2]])
        new_list = sorted(new_list, key=lambda x: x[1])
        actions.append(new_list[0][0])
        return new_list[0][1], new_list[0][2]

    while state.is_goal_state() == 0:
        before = state.get_targets_positions()
        k, state = router()
        after = state.get_targets_positions()
        if len(before) != len(after):
            target_list.remove([state.get_agent_position()])
        crowd_matrix[state.get_agent_position()[0]][state.get_agent_position()[1]] += 0.1
        g += k

    return actions


if __name__ == "__main__":
    play('medium', astar, delay=100)
