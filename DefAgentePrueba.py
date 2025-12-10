"""Uses Stable-Baselines3 to train agents in the Knights-Archers-Zombies environment using SuperSuit vector envs.

This environment requires using SuperSuit's Black Death wrapper, to handle agent death.

For more information, see https://stable-baselines3.readthedocs.io/en/master/modules/ppo.html

Author: Elliot (https://github.com/elliottower)
"""
from __future__ import annotations

import glob
import os
import time

import torch
import numpy as np
import supersuit as ss
from stable_baselines3 import PPO
from stable_baselines3.ppo import CnnPolicy, MlpPolicy
from stable_baselines3.common.noise import NormalActionNoise
from skimage.segmentation import mark_boundaries
import tkinter as tk
from lime import lime_image
from PIL import Image
import matplotlib.pyplot as plt
from skimage.color import rgb2gray
import matplotlib.ticker as mticker

from datetime import datetime
from Prueba.src import global_variables as gv
from Prueba.src import constants as const
from Explainability import explainability
from Logging import logging
#from Prueba.Information import information
import pygame

import sys
sys.path.append("PruebaCompleta") 
import Prueba_v10




def train(env_fn, steps: int = 10_000, seed: int | None = 0, **env_kwargs):
    # Train a single model to play as each agent in an AEC environment
    env = env_fn.parallel_env(**env_kwargs)

    # Add black death wrapper so the number of agents stays constant
    # MarkovVectorEnv does not support environments with varying numbers of active agents unless black_death is set to True
    env = ss.black_death_v3(env)

    # Pre-process using SuperSuit
    visual_observation = not env.unwrapped.vector_state

    env.reset(seed=seed)

    print(f"Starting training on {str(env.metadata['name'])}.")

    env = ss.pettingzoo_env_to_vec_env_v1(env)
    env = ss.concat_vec_envs_v1(env, 8, num_cpus=1, base_class="stable_baselines3")

    n_actions = env.action_space.shape[-1]
    action_noise = NormalActionNoise(mean=np.zeros(n_actions), sigma=0.1 * np.ones(n_actions))
    print(action_noise)
    # Use a CNN policy if the observation space is visual
    # policy_kwargs=dict(normalize_images=False)
    model = PPO(
        #CnnPolicy if visual_observation else MlpPolicy,
        MlpPolicy,
        env,
        verbose=3,
        batch_size=256,
        learning_rate=0.0003
        #ent_coef=0.0
        #policy_kwargs=policy_kwargs
    )

    print("STEPS",steps)
    model.learn(total_timesteps=steps)

    model.save(f"{env.unwrapped.metadata.get('name')}_{time.strftime('%Y%m%d-%H%M%S')}")

    print("Model has been saved.")

    print(f"Finished training on {str(env.unwrapped.metadata['name'])}.")

    env.close()



def train2(env_fn, steps: int = 10_000, seed: int | None = 0, **env_kwargs):
    # Train a single model to play as each agent in an AEC environment
    env = env_fn.parallel_env(**env_kwargs)

    # Add black death wrapper so the number of agents stays constant
    # MarkovVectorEnv does not support environments with varying numbers of active agents unless black_death is set to True
    env = ss.black_death_v3(env)

    # Pre-process using SuperSuit
    visual_observation = not env.unwrapped.vector_state
    # if visual_observation:
    #     # If the observation space is visual, reduce the color channels, resize from 512px to 84px, and apply frame stacking
    #     env = ss.color_reduction_v0(env, mode="B")
    #     env = ss.resize_v1(env, x_size=84, y_size=84)
    #     env = ss.frame_stack_v1(env, 3)

    env.reset(seed=seed)

    print(f"Starting training on {str(env.metadata['name'])}.")

    env = ss.pettingzoo_env_to_vec_env_v1(env)
    env = ss.concat_vec_envs_v1(env, 8, num_cpus=1, base_class="stable_baselines3")

    # Use a CNN policy if the observation space is visual
    try:
        latest_policy = max(
            glob.glob(f"{str(env.unwrapped.metadata['name'])}*.zip"), key=os.path.getctime
        )
    except ValueError:
        print("Policy not found.")
        exit(0)
    model = PPO.load(latest_policy,env)

    print("STEPS",steps)
    model.learn(total_timesteps=steps)

    model.save(f"{env.unwrapped.metadata.get('name')}_{time.strftime('%Y%m%d-%H%M%S')}")

    print("Model has been saved.")

    print(f"Finished training on {str(env.unwrapped.metadata['name'])}.")

    env.close()



def eval(env_fn, num_games: int = 100, render_mode: str | None = None, **env_kwargs):
    # Evaluate a trained agent vs a random agent
    env = env_fn.env(render_mode=render_mode, **env_kwargs)
    # Pre-process using SuperSuit
    visual_observation = not env.unwrapped.vector_state

    print(
        f"\nStarting evaluation on {str(env.metadata['name'])} (num_games={num_games}, render_mode={render_mode})"
    )

    try:
        latest_policy = max(
            glob.glob(f"{env.metadata['name']}*.zip"), key=os.path.getctime
        )
    except ValueError:
        print("Policy not found.")
        exit(0)

    model = PPO.load(latest_policy)

    #rewards = {agent: 0 for agent in env.possible_agents}   # EVAL
    gv.num_terminated_successfully = 0   # EVAL
    gv.num_terminated_max_cycles  = 0   # EVAL
    gv.num_terminated_killed_agents  = 0   # EVAL
    gv.num_some_killed_agents  = 0   # EVAL
    total_rewards = {agent: 0.0 for agent in env.possible_agents}   # EVAL

    current_time = time.strftime('%H-%M-%S')
    current_day = time.strftime('%d')
    current_month = time.strftime('%m')

    pygame.init()
    explain = explainability("Explainability")

    log = logging("Results")


    gv.num_cycles_reinit=0
    gv.num_cycles_searching0=0
    gv.num_cycles_searching1=0

    # Note: we evaluate here using an AEC environments, to allow for easy A/B testing against random policies
    # For example, we can see here that using a random agent for archer_0 results in less points than the trained agent
    for i in range(num_games):
        env.reset(seed=i)
        env.action_space(env.possible_agents[0]).seed(i)
        pause = False
        stepBy = 0 # Si = 0, avanza        

        gv.terminated_successfully = False   # EVAL
        gv.terminated_max_cycles = False   # EVAL
        gv.terminated_killed_agents = False   # EVAL
        gv.terminated_enemies_bottom =  False
        gv.some_killed_agents = False   # EVAL

        num_cycles=0
        for agent in env.agent_iter():
            obs, reward, termination, truncation, info = env.last()
            total_rewards[agent] += reward
         
            if termination or truncation:
                #if termination:   # EVAL
                #    gv.terminated_successfully = True   # EVAL
                print("GAME OVER")
                break
            else:
                act = model.predict(obs, deterministic=True)[0]            

            env.step(act)
 
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_p: # PAUSE
                        pause = not pause                
                    if event.key == pygame.K_r: # RESET
                        env.reset(options=0)                                               
            if pause:
                while 1: 
                    for event in pygame.event.get():  
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_s: # STORE AN STATE
                                env.reset(options=1)
                            elif event.key == pygame.K_b: # BACK IN THE LIST OF STORED STATES
                                env.reset(options=2)
                            elif event.key == pygame.K_f: # FORWARD IN THE LIST OF STORED STATES
                                env.reset(options=3)
                            elif event.key == pygame.K_p: # LEAVE PAUSE
                                pause = not pause
                            elif event.key == pygame.K_n: # STEP BY STEP
                                stepBy = 1
                            elif event.key == pygame.K_v: # VISUALIZATION WINDOW
                                
                                for agent in env.agents:
                                    obs=env.observe(agent)
                                    act = model.predict(obs, deterministic=True)[0]                         
                                    explain.shap(obs,model.predict,agent,act)  

                                for agent in env.agents:
                                    obs=env.observe(agent)
                                    act = model.predict(obs, deterministic=True)[0] 
                                    explain.lime(obs,model.predict,agent)

                                env.reset(options=4)                                
                            elif event.key == pygame.K_m: # MOVE AGENTS                   
                                env.reset(options=5)
                            # Explainability with LIME
                            elif event.key == pygame.K_l:
                                for agent in env.agents:
                                    obs=env.observe(agent)
                                    act = model.predict(obs, deterministic=True)[0] 
                                    explain.lime(obs,model.predict,agent)
                            # Explainability with SHAP
                            elif event.key == pygame.K_h:
                                for agent in env.agents:
                                    obs=env.observe(agent)
                                    act = model.predict(obs, deterministic=True)[0]                         
                                    explain.shap(obs,model.predict,agent,act)      
                            # Explainability with Omnixai dron2
                            elif event.key == pygame.K_o:
                                print("AGENTE:",env.agents[0])
                                #for agent in env.agents:
                                obs=env.observe(env.agents[0])
                                act = model.predict(obs, deterministic=True)[0]                         
                                explain.omnixai(obs,model,act,agent)
                                # gv.omnixai_things.append(a)
                                # print(len(gv.omnixai_things[0]))
                            
                            # Explainability with Omnixai dron1
                            elif event.key == pygame.K_i:
                                print("AGENTE:",env.agents[1])
                                obs=env.observe(env.agents[1])
                                act = model.predict(obs, deterministic=True)[0]                         
                                explain.omnixai(obs,model,act,agent)
                               
                                                              
                            # Explainability with Saliency
                            elif event.key == pygame.K_y:
                                for agent in env.agents:
                                    obs=env.observe(agent)
                                    act = model.predict(obs, deterministic=True)[0]                         
                                    explain.saliency_ic(obs,model.predict,agent,act,model.policy.extract_features,model.policy.mlp_extractor.policy_net[0])                                                                                   

                    if stepBy == 1: # paso a paso
                        stepBy = 0
                        break

                    if pause == False:
                        break       

            
            num_cycles+=1
        
        if gv.terminated_successfully:   # EVAL
            gv.num_terminated_successfully += 1   # EVAL
        if gv.terminated_enemies_bottom:   # EVAL
            gv.num_terminated_enemies_bottom += 1   # EVAL
        if gv.terminated_max_cycles:   # EVAL
            gv.num_terminated_max_cycles += 1   # EVAL
        if gv.terminated_killed_agents:   # EVAL
            gv.num_terminated_killed_agents  += 1   # EVAL
        if gv.some_killed_agents:   # EVAL
            gv.num_some_killed_agents  += 1   # EVAL   
        
        #gv.num_cycles_total += num_cycles

    env.close()

     # Calculate average rewards
    gv.avg_reward = sum(total_rewards.values()) / len(total_rewards.values())
    gv.avg_reward_per_agent = {agent: total_rewards[agent] / num_games for agent in env.possible_agents}

    log.savefile(num_games,total_rewards)

    return gv.avg_reward


if __name__ == "__main__":
    env_fn = Prueba_v10

    # Set vector_state to false in order to use visual observations (significantly longer training time)
    env_kwargs = dict(max_cycles=1500, max_zombies=8, vector_state=False)

    # Train a model (takes ~5 minutes on a laptop CPU)
    #train(env_fn, steps=6000000, seed=0, **env_kwargs)

    # Train a model (takes ~5 minutes on a laptop CPU)
    #train2(env_fn, steps=2000000, seed=0, **env_kwargs)

    # Evaluate 10 games (takes ~10 seconds on a laptop CPU)
    #eval(env_fn, num_games=50, render_mode=None, **env_kwargs)

    # Watch 2 games (takes ~10 se4conds on a laptop CPU)
    eval(env_fn, num_games=5, render_mode="human", **env_kwargs)
    
