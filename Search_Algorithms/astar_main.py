from operator import truediv
from env.env import *

def astar(state):
    actions = []
    #agent_start_loc = state.get_agent_position()
    crowd_matrix = [[0 for _ in range(state.get_grid_size()[1])] for _ in range(state.get_grid_size()[0])]
    crowd_matrix[state.get_agent_position()[0]][state.get_agent_position()[1]] = 1
    g = 0

    def nearest_star_finder():
        x = state.get_targets_positions()
        min_dist = 1000
        nearest_star = ["inf", "inf"]
        for i in x:
            if ((state.get_agent_position()[0] - i[0])**2 +(state.get_agent_position()[1] - i[1])**2)**0.5< min_dist:
                min_dist = ((state.get_agent_position()[0] - i[0])**2 +(state.get_agent_position()[1] - i[1])**2)**0.5
                nearest_star = i
        return nearest_star

    def heuristic(agent_pos,nearest_star):
        #manhattan_dist = abs(agent_start_loc[0]-state.get_agent_position()[0])+abs(agent_start_loc[1]-state.get_agent_position()[1])
        return ((agent_pos[0]-nearest_star[0])**2+(agent_pos[1]-nearest_star[1])**2)**0.5 #- manhattan_dist



    def cost_function(position,nearest_star,field_cost):
            return g+field_cost+10*heuristic(position,nearest_star)+90*crowd_matrix[position[0]][position[1]]


    def enemy_collision(position):
        if state.get_enemy_next_position() == position:
            return True
        else:
            return False



    def router():
        possible_moves = state.get_successors()
        new_list = []
        nearest = nearest_star_finder()
        for i in possible_moves:
            if i[0] == "L" and enemy_collision((state.get_agent_position()[0], state.get_agent_position()[1] - 1)) == 0:
                new_list.append([i[0], cost_function((state.get_agent_position()[0], state.get_agent_position()[1] - 1),nearest,i[1]), i[2]])
            elif i[0] == "U" and enemy_collision((state.get_agent_position()[0] - 1, state.get_agent_position()[1])) == 0:
                new_list.append([i[0], cost_function((state.get_agent_position()[0] - 1, state.get_agent_position()[1]),nearest,i[1]), i[2]])
            elif i[0] == "R" and enemy_collision((state.get_agent_position()[0], state.get_agent_position()[1] + 1)) == 0:
                new_list.append([i[0], cost_function((state.get_agent_position()[0], state.get_agent_position()[1] + 1),nearest,i[1]), i[2]])
            elif i[0] == "D" and enemy_collision((state.get_agent_position()[0] + 1,state.get_agent_position()[1])) == 0:
                new_list.append([i[0], cost_function((state.get_agent_position()[0] + 1,state.get_agent_position()[1]),nearest,i[1]), i[2]])
        new_list = sorted(new_list, key=lambda x: x[1])
        actions.append(new_list[0][0])
        return new_list[0][1],new_list[0][2]

    while state.is_goal_state() == 0:
        k,state = router()
        crowd_matrix[state.get_agent_position()[0]][state.get_agent_position()[1]] += 1
        g +=k



    return actions

if __name__ == "__main__":
    play('easy', astar, delay=500)