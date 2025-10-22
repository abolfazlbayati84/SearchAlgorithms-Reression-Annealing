from operator import truediv
from math import sqrt
from env.env import *

def astar(state):
    actions = []
    start_state_location = state.get_agent_position()
    g = 0

    def nearest_star_finder():
        x = state.get_targets_positions()
        min_dist = 1000
        nearest_star = ["inf", "inf"]
        for i in x:
            if sqrt((state.get_agent_position()[0] - i[0])**2 +(state.get_agent_position()[1] - i[1])**2) < min_dist:
                min_dist = sqrt((state.get_agent_position()[0] - i[0])**2 +(state.get_agent_position()[1] - i[1])**2)
                nearest_star = i
        return nearest_star

    def heuristic(agent_pos,nearest_star):

        dist = sqrt((agent_pos[0]-nearest_star[0])**2+(agent_pos[1]-nearest_star[1])**2)
        start_loc_dist = abs(agent_pos[0]-start_state_location[0])+abs(agent_pos[1]-start_state_location[1])
        return dist-start_loc_dist

    def cost_function(position,nearest_star):
            return g+heuristic(position,nearest_star)


    def enemy_collision(position):
        if state.get_enemy_next_position() == position:
            return True
        else:
            return False

    def traversable_blocks():
        x = state.get_successors()
        for i in x:
            if i[2].is_bush_position(i[2].get_agent_position()):
                x.remove(i)

        return x


    def router():
        possible_moves = traversable_blocks()
        new_list = []
        nearest = nearest_star_finder()
        for i in possible_moves:
            if i[0] == "L" and enemy_collision((state.get_agent_position()[0], state.get_agent_position()[1] - 1)) == 0:
                new_list.append([i[0], cost_function((state.get_agent_position()[0], state.get_agent_position()[1] - 1),nearest), i[2]])
            elif i[0] == "U" and enemy_collision((state.get_agent_position()[0] - 1, state.get_agent_position()[1])) == 0:
                new_list.append([i[0], cost_function((state.get_agent_position()[0] - 1, state.get_agent_position()[1]),nearest), i[2]])
            elif i[0] == "R" and enemy_collision((state.get_agent_position()[0], state.get_agent_position()[1] + 1)) == 0:
                new_list.append([i[0], cost_function((state.get_agent_position()[0], state.get_agent_position()[1] + 1),nearest), i[2]])
            elif i[0] == "D" and enemy_collision((state.get_agent_position()[0] + 1,state.get_agent_position()[1])) == 0:
                new_list.append([i[0], cost_function((state.get_agent_position()[0] + 1,state.get_agent_position()[1]),nearest), i[2]])
        new_list = sorted(new_list, key=lambda x: x[1])
        if len(actions) != 0:
            if new_list[0][0] == "L" and actions[-1] == "R" and len(traversable_blocks()) != 1:
                new_list.pop(0)
            if new_list[0][0] == "R" and actions[-1] == "L" and len(traversable_blocks()) != 1:
                new_list.pop(0)
            if new_list[0][0] == "D" and actions[-1] == "U" and len(traversable_blocks()) != 1:
                new_list.pop(0)
            if new_list[0][0] == "U" and actions[-1] == "D" and len(traversable_blocks()) != 1:
                new_list.pop(0)
        actions.append(new_list[0][0])
        return new_list[0][2]

    while state.is_goal_state() == 0:
        state = router()
        g += 1



    return actions

if __name__ == "__main__":
    play('easy', astar, delay=500)