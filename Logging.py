import os
import numpy as np
import sys

import time
from Prueba.src import global_variables as gv

class logging():
    def __init__(self,directory):
        self.directory = directory
        os.makedirs(self.directory, exist_ok=True)

    #@property
    def savefile(self,num_games,total_rewards):
    # Get current time and date information
        current_time = time.strftime('%H-%M-%S')
        current_day = time.strftime('%d')
        current_month = time.strftime('%m')

        # Calculate the percentage of games
        percentage_terminated_successfully = (gv.num_terminated_successfully / num_games) * 100
        percentage_terminated_max_cycles = (gv.num_terminated_max_cycles / num_games) * 100
        percentage_terminated_enemies_bottom = (gv.num_terminated_enemies_bottom / num_games) * 100        
        percentage_terminated_killed_agents = (gv.num_terminated_killed_agents / num_games) * 100
        percentage_some_killed_agents = (gv.num_some_killed_agents / num_games) * 100
        
        average_num_cycles_reinit = (gv.num_cycles_reinit / num_games)
        average_num_cycles_searching0 = (gv.num_cycles_searching0 / num_games)
        average_num_cycles_searching1 = (gv.num_cycles_searching1 / num_games)


        # Construct the filename with current time, day, and month
        filename = os.path.join(self.directory, f"Evaluacion_{current_time}_{current_day}_{current_month}.txt")

        # Write the evaluation statistics to the text file
        with open(filename, "a") as file:
            file.write(f"\nEvaluation Statistics - Time: {current_time} Date: {current_day}-{current_month}\n")
            file.write(f"Total Games: {num_games}\n")
            file.write(f"Games Terminated Successfully: {gv.num_terminated_successfully}\n")
            file.write(f"Percentage of Games Terminated Successfully: {percentage_terminated_successfully}%\n")
            file.write(f"Percentage of Games Terminated Enemies bottom: {percentage_terminated_enemies_bottom}%\n")            
            file.write(f"Percentage of Games Terminated Max Cycles: {percentage_terminated_max_cycles}%\n")
            file.write(f"Percentage of Games Terminated Killed Agents: {percentage_terminated_killed_agents}%\n")
            file.write(f"Percentage of Games Some Killed Agents: {percentage_some_killed_agents}%\n") 
            file.write(f"Avg Number of Cycles (adding up all agents) reinit: {average_num_cycles_reinit}\n")                                     
            file.write(f"Avg Number of Cycles (adding up all agents) searching state 0 : {average_num_cycles_searching0}\n")                         
            file.write(f"Avg Number of Cycles (adding up all agents) searching state 1 : {average_num_cycles_searching1}\n")                                     
            file.write(f"Avg reward: {gv.avg_reward}\n")
            file.write("Avg reward per agent, per game: ")
            for agent, reward in gv.avg_reward_per_agent.items():
                file.write(f"{agent}: {reward} ")
            file.write("\n")
            file.write("Full rewards: ")
            for agent, reward in total_rewards.items():
                file.write(f"{agent}: {reward} ")
            file.write("\n")
        
