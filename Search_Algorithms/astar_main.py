from operator import truediv
from math import sqrt
from env.env import *

def astar(state):
    actions = []
    prev_state = state
    is_prev_used = False
    black_list =[]
    g = 0
    start_state_location = state.get_agent_position()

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
        dist = sqrt((agent_pos[0] - nearest_star[0]) ** 2 + (agent_pos[1] - nearest_star[1]) ** 2)
        start_loc_dist = abs(agent_pos[0] - start_state_location[0]) + abs(agent_pos[1] - start_state_location[1])
        return dist - start_loc_dist


    def cost_function(position,nearest_star):
            return g + state.is_bush_position(position)*4 +heuristic(position,nearest_star)


    def enemy_collision(position):
        if state.get_enemy_next_position() == position:
            return True
        else:
            return False

    def check_possibility_of_moves(new_list):
        newer_list = []
        if len(new_list) >=2:
            for i in new_list:
                if i[2].get_agent_position() not in black_list:
                    newer_list.append(i)

        elif len(new_list) == 1:
            newer_list = new_list

        return newer_list




    def router(state):
        possible_moves = state.get_successors()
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
        new_list = check_possibility_of_moves(new_list)

        if len(new_list)!= 0 :
            actions.append(new_list[0][0])
            return new_list[0][2]
        else:
            black_list.pop(-1)
            is_prev_used = True
            return prev_state



    while state.is_goal_state() == 0:
        while is_prev_used == 0:
            black_list.append(state.get_agent_position())
            prev_state = state

        state = router(state)


        g += 1


    return actions

if __name__ == "__main__":
    play('easy', astar, delay=500)