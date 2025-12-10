# noqa: D212, D415
"""
# Knights Archers Zombies ('KAZ')

```{figure} butterfly_knights_archers_zombies.gif
:width: 200px
:name: knights_archers_zombies
```
This environment is part of the <a href='..'>butterfly environments</a>. Please read that page first for general information.

| Import               | `import Prueba_v10` |
|----------------------|----------------------------------------------------------------|
| Actions              | Discrete                                                       |
| Parallel API         | Yes                                                            |
| Manual Control       | Yes                                                             |
| Agents               | `agents= ['archer_0', 'archer_1', 'knight_0', 'knight_1']`     |
| Agents               | 4                                                              |
| Action Shape         | (1,)                                                           |
| Action Values        | [0, NUM_ACTIONS-1]                                             |
| Observation Shape    | (512, 512, 3)                                                  |
| Observation Values   | (0, 255)                                                       |
| State Shape          | (720, 1280, 3)                                                 |
| State Values         | (0, 255)                                                       |


Zombies walk from the top border of the screen down to the bottom border in unpredictable paths. The agents you control are knights and archers (default 2 knights and 2 archers) that are initially positioned at the bottom border of the screen. Each agent can rotate clockwise or counter-clockwise
and move forward or backward. Each agent can also attack to kill zombies. When a knight attacks, it swings a mace in an arc in front of its current heading direction. When an archer attacks, it fires an arrow in a straight line in the direction of the archer's heading. The game ends when all
agents die (collide with a zombie) or a zombie reaches the bottom screen border. A knight is rewarded 1 point when its mace hits and kills a zombie. An archer is rewarded 1 point when one of their arrows hits and kills a zombie.
There are two possible observation types for this environment, vectorized and image-based.

#### Vectorized (Default)
Pass the argument `vector_state=True` to the environment.

The observation is an (N+1)x5 array for each agent, where `N = num_archers + num_knights + num_swords + max_arrows + max_zombies`.
> Note that `num_swords = num_knights`

The ordering of the rows of the observation look something like this:
```
[
[current agent],
[archer 1],
...,
[archer N],
[knight 1],
...
[knight M],
[sword 1],
...
[sword M],
[arrow 1],
...
[arrow max_arrows],
[zombie 1],
...
[zombie max_zombies]
]
```

In total, there will be N+1 rows. Rows with no entities will be all 0, but the ordering of the entities will not change.

**Vector Breakdown**

This breaks down what a row in the observation means. All distances are normalized to [0, 1].
Note that for positions, [0, 0] is the top left corner of the image. Down is positive y, Left is positive x.

For the vector for `current agent`:
- The first value means nothing and will always be 0.
- The next four values are the position and angle of the current agent.
  - The first two values are position values, normalized to the width and height of the image respectively.
  - The final two values are heading of the agent represented as a unit vector.

For everything else:
- Each row of the matrix (this is an 5 wide vector) has a breakdown that looks something like this:
  - The first value is the absolute distance between an entity and the current agent.
  - The next four values are relative position and absolute angles of each entity relative to the current agent.
    - The first two values are position values relative to the current agent.
    - The final two values are the angle of the entity represented as a directional unit vector relative to the world.

**Typemasks**

There is an option to prepend a typemask to each row vector. This can be enabled by passing `use_typemasks=True` as a kwarg.

The typemask is a NUM_ACTIONS wide vector, that looks something like this:
```
[0., 0., 0., 1., 0., 0.]
```

Each value corresponds to either
```
[zombie, archer, knight, sword, arrow, current agent]
```

If there is no entity there, the whole typemask (as well as the whole state vector) will be 0.

As a result, setting `use_typemask=True` results in the observation being a (N+1)x11 vector.

**Sequence Space** (Experimental)

There is an option to also pass `sequence_space=True` as a kwarg to the environment. This just removes all non-existent entities from the observation and state vectors. Note that this is **still experimental** as the state and observation size are no longer constant. In particular, `N` is now a
variable number.

#### Image-based
Pass the argument `vector_state=False` to the environment.

Each agent observes the environment as a square region around itself, with its own body in the center of the square. The observation is represented as a 512x512 pixel image around the agent, or in other words, a 16x16 agent sized space around the agent.

### Manual Control

Move the archer using the 'W', 'A', 'S' and 'D' keys. Shoot the Arrow using 'F' key. Rotate the archer using 'Q' and 'E' keys.
Press 'X' key to spawn a new archer.

Move the knight using the 'I', 'J', 'K' and 'L' keys. Stab the Sword using ';' key. Rotate the knight using 'U' and 'O' keys.
Press 'M' key to spawn a new knight.



### Arguments

``` python
Prueba_v10.env(
  spawn_rate=20,
  num_archers=1,
  num_knights=1,
  max_zombies=10,
  max_arrows=10,
  killable_knights=True,
  killable_archers=True,
  pad_observation=True,
  line_death=False,
  max_cycles=900,
  vector_state=True,
  use_typemasks=False,
  sequence_space=False,
```

`spawn_rate`:  how many cycles before a new zombie is spawned. A lower number means zombies are spawned at a higher rate.

`num_archers`:  how many archer agents initially spawn.

`num_knights`:  how many knight agents initially spawn.

`max_zombies`: maximum number of zombies that can exist at a time

`max_arrows`: maximum number of arrows that can exist at a time

`killable_knights`:  if set to False, knight agents cannot be killed by zombies.

`killable_archers`:  if set to False, archer agents cannot be killed by zombies.

`pad_observation`:  if agents are near edge of environment, their observation cannot form a 40x40 grid. If this is set to True, the observation is padded with black.

`line_death`:  if set to False, agents do not die when they touch the top or bottom border. If True, agents die as soon as they touch the top or bottom border.

`vector_state`: whether to use vectorized state, if set to `False`, an image-based observation will be provided instead.

`use_typemasks`: only relevant when `vector_state=True` is set, adds typemasks to the vectors.

`sequence_space`: **experimental**, only relevant when `vector_state=True` is set, removes non-existent entities in the vector state.


### Version History

* v10: Add vectorizable state space (1.17.0)
* v9: Code rewrite and numerous fixes (1.16.0)
* v8: Code cleanup and several bug fixes (1.14.0)
* v7: Minor bug fix relating to end of episode crash (1.6.0)
* v6: Fixed reward structure (1.5.2)
* v5: Removed black death argument (1.5.0)
* v4: Fixed observation and rendering issues (1.4.2)
* v3: Misc bug fixes, bumped PyGame and PyMunk version (1.4.0)
* v2: Fixed bug in how `dones` were computed (1.3.1)
* v1: Fixes to how all environments handle premature death (1.3.0)
* v0: Initial versions release (1.0.0)

"""

import os
import sys
from itertools import repeat
import time
import math

import gymnasium
import numpy as np
import pygame
import pygame.gfxdraw
from gymnasium.spaces import Box, Discrete, Sequence
from gymnasium.utils import EzPickle, seeding
from random import seed
from random import random
from datetime import datetime
from lime import lime_image
import sys
from Prueba.manual_policy import ManualPolicy
from Prueba.src import constants as const
from Prueba.src import global_variables as gv
from Prueba.src.img import get_image
from Prueba.src.players import Archer, Knight
from Prueba.src.weapons import Arrow, Sword
from Prueba.src.zombie import Zombie
from Prueba.src.bomb import Bomb
from pettingzoo.utils import agent_selector, wrappers
from pettingzoo.utils.conversions import parallel_wrapper_fn
from pettingzoo import AECEnv
from Prueba.Information import information
import matplotlib.pyplot as plt

sys.dont_write_bytecode = True


__all__ = ["ManualPolicy", "env", "parallel_env", "raw_env"]


def env(**kwargs):
    env = raw_env(**kwargs)
    env = wrappers.AssertOutOfBoundsWrapper(env)
    # check if the actions are within the allowed action space and, if not, throw an error
    env = wrappers.OrderEnforcingWrapper(env)
    # helps prevent out-of-order operations
    return env


parallel_env = parallel_wrapper_fn(env)


class raw_env(AECEnv, EzPickle):
    metadata = {
        "render_modes": ["human", "rgb_array"],
        "name": "Prueba_v10",
        "is_parallelizable": True,
        "render_fps": const.FPS,
        "has_manual_policy": True,
    }

    def __init__(
        self,
        spawn_rate=20,
        num_archers=1,
        num_knights=1,
        max_zombies=4,
        max_arrows=0,
        max_bombs=5,
        killable_knights=True,
        killable_archers=True,
        pad_observation=True,
        line_death=False,
        max_cycles=900,
        vector_state=True,
        use_typemasks=False,
        sequence_space=False,
        render_mode=None,
    ):
        EzPickle.__init__(
            self,
            spawn_rate=spawn_rate,
            num_archers=num_archers,
            num_knights=num_knights,
            max_zombies=max_zombies,
            max_arrows=max_arrows,
            max_bombs=max_bombs,     
            killable_knights=killable_knights,
            killable_archers=killable_archers,
            pad_observation=pad_observation,
            line_death=line_death,
            max_cycles=max_cycles,
            vector_state=vector_state,
            use_typemasks=use_typemasks,
            sequence_space=sequence_space,
            render_mode=render_mode,
        )
        # variable state space
        self.sequence_space = sequence_space
        if self.sequence_space:
            assert vector_state, "vector_state must be True if sequence_space is True."

            assert (
                use_typemasks
            ), "use_typemasks should be True if sequence_space is True"
 
        #This line sets a variable called vector_state which indicates whether a vectorized state or an #image state (RGB) will be used. 
        #If vector_state is True, a vectorized state will be used. If False, an image state (RGB) will be used.
        self.vector_state = vector_state

 
        # Calculates the total number of elements tracked in the environment. These are the elements that will be included in the state of the environment.
        # RSSH: we only include the targeted zombie
        self.num_tracked = (
            num_archers + num_knights  + num_knights + max_arrows + max_zombies + max_bombs
        )
        self.use_typemasks = True if sequence_space else use_typemasks
 
        # Sets the width of type masks to NUM_ACTIONS units
        self.typemask_width = const.NUM_ACTIONS
 
        #Calculates the width of the vectorized state. If use_typemasks is True, the width of the vectorized state will be the sum of 4 units 
        # (without type masks) and the value of self.typemask_width. If use_typemasks is False, the width of the vectorized state will be only 4 units.
        self.vector_width = 5 + self.typemask_width if use_typemasks else 5 # RSSH Z component

        # Game Status
        self.frames = 0
        self.render_mode = render_mode # tells how the game will be graphically represented
        self.screen = None
        self.info_instance = information("mi_directorio")

        # Game Constants                
        current_time_seconds = int(time.time()*1000) #Lucia    
        #self._seed(2023) # RSSH
        self._seed(current_time_seconds % 100000) #Lucia
        print(f"Seed: {current_time_seconds  % 100000}")

        self.spawn_rate = spawn_rate
        self.max_cycles = max_cycles
        self.pad_observation = pad_observation
        self.killable_knights = killable_knights
        self.killable_archers = killable_archers
        self.line_death = line_death
        self.num_archers = num_archers
        self.num_knights = num_knights
        self.max_zombies = max_zombies
        self.max_swords = self.num_knights
        self.max_arrows = max_arrows
        self.max_bombs = max_bombs


        # RSSH
        self.swap_v=0
        self.swap_h=0

        self.index_stored_state=-1
        self.num_stored_state=0
        self.stored_states=[]
        self.stored_state ={}

        # Represents agents to remove at end of cycle
        self.kill_list = []
        self.agent_list = []
        self.agents = []
        self.dead_agents = []

        #Here an empty dictionary called agent_name_mapping is initialized. This dictionary will be used to assign a unique index to each agent in the environment. Each agent will have a name (e.g. "archer_0", "knight_1") 
        # that will serve as a key in the dictionary, and the corresponding value will be its index.
        self.agent_name_mapping = {}
        a_count = 0
        # for loop to create names and assign indexes to archers and knights
        for i in range(self.num_archers):
            a_name = "dron2_" + str(i)
            self.agents.append(a_name)
            self.agent_name_mapping[a_name] = a_count
            a_count += 1
        for i in range(self.num_knights):
            k_name = "dron1_" + str(i)
            self.agents.append(k_name)
            self.agent_name_mapping[k_name] = a_count
            a_count += 1
        # This means that the observation space will be an image 512 pixels wide, 512 pixels high and 3 color channels (RGB).
        shape = (
            [const.ObsM, const.ObsM, 1]
            if not self.vector_state
            else [1 + self.num_tracked - self.max_zombies + 1 - self.max_bombs, self.vector_width + 1]
        )

        #  define the minimum (low) and maximum (high) values of the observation space, as well as the data type (dtype) to be used in the observation space.
        low = -1.0 if not self.vector_state else -1.0
        high = 1.0 if not self.vector_state else 1.0
        dtype = np.float32 if not self.vector_state else np.float64

        
        #This is used to stack observations in a time sequence. Then, an observation space is created for each agent using a dictionary similar to the previous case.        
        if not self.sequence_space:
            obs_space = Box(low=low, high=high, shape=shape, dtype=dtype)
            self.observation_spaces = dict(
                zip(
                    self.agents,
                    [obs_space for _ in enumerate(self.agents)],
                )
            )
        else:
            box_space = Box(low=low, high=high, shape=[shape[-1]], dtype=dtype)
            obs_space = Sequence(space=box_space, stack=True)
            self.observation_spaces = dict(
                zip(
                    self.agents,
                    [obs_space for _ in enumerate(self.agents)],
                )
            )
       
        dtype = np.float32
        act_space = Box(low=low, high=high, shape=(const.NUM_ACTIONS,), dtype=dtype)
        self.action_spaces = dict(
            zip(
                    self.agents,
                    [act_space for _ in enumerate(self.agents)],
                )
            )


        shape = (
            [const.M, const.M, 1]
            if not self.vector_state
            else [self.num_tracked, self.vector_width]
        )

        low = -1.0 if not self.vector_state else -1.0
        high = 1.0 if not self.vector_state else 1.0
        dtype = np.float32 if not self.vector_state else np.float64
        self.state_space = Box(
            low=low,
            high=high,
            shape=shape,
            dtype=dtype,
        )
        self.possible_agents = self.agents

        if self.render_mode == "human":
            self.clock = pygame.time.Clock()

        self.left_wall = get_image(os.path.join("img", "left_wall.png"))
        self.right_wall = get_image(os.path.join("img", "right_wall.png"))
        self.right_wall_rect = self.right_wall.get_rect()
        self.right_wall_rect.left = const.SCREEN_WIDTH - self.right_wall_rect.width
        self.floor_patch1 = get_image(os.path.join("img", "patch1.png"))
        self.floor_patch2 = get_image(os.path.join("img", "patch2.png"))
        self.floor_patch3 = get_image(os.path.join("img", "patch3.png"))
        self.floor_patch4 = get_image(os.path.join("img", "patch4.png"))

        self._agent_selector = agent_selector(self.agents)

        ## MATRIX FOR STATES MANAGEMENT
        self.GeneralMatrix = np.ones((const.M, const.M, 1), dtype=np.int8) * 0

        self.reinit()


    def observation_space(self, agent):
        return self.observation_spaces[agent]

    def action_space(self, agent):
        return self.action_spaces[agent]

    def _seed(self, seed=None):
        self.np_random, seed = seeding.np_random(seed)


    # RSSH:Spawn Zombies at Random Location at every 100 iterations
    def movement_zombie(self):

        self.zombie_spawn_rate += 1
        if self.zombie_spawn_rate >= 5: 
            self.zombie_spawn_rate = 0
            for zombie in self.zombie_list:
                #act = self.np_random.integers(0, 5)
                act = self.np_random.integers(0, 3)
                if act == 0:
                    zombie.rect.x += const.ZOMBIE_X_SPEED/5
                elif act == 1:
                    zombie.rect.x -= const.ZOMBIE_X_SPEED/5
                elif act == 2:
                    zombie.rect.y += const.ZOMBIE_Y_SPEED/5
                elif act == 3:
                    zombie.rect.y += const.ZOMBIE_Y_SPEED/5
                elif act == 4:
                    zombie.rect.z += const.ZOMBIE_Z_SPEED/5
                elif act == 5:
                    zombie.rect.z -= const.ZOMBIE_Z_SPEED/5

                zombie.rect.x = max(min(zombie.rect.x, (1-const.MARGIN_ZB) * const.SCREEN_WIDTH), const.MARGIN_ZB * const.SCREEN_WIDTH)
                zombie.rect.y = max(min(zombie.rect.y, (1-const.MARGIN_ZB) * const.SCREEN_HEIGHT), const.MARGIN_ZB * const.SCREEN_HEIGHT)
                zombie.z = max(min(0, (1-(const.MARGIN)) * const.SCREEN_Z), (const.MARGIN) * const.SCREEN_Z)

            self.assign_targets() # RSSH: assign targets again


    # RSSH Spawn Zombies at Random Location at the start point
    # def spawn_zombie_start(self):
    #     for i in range(self.max_zombies):                        
    #         zombie = Zombie(self.np_random)            
    #         zombie.rect.x = self.np_random.integers(0+const.MARGIN_ZB*const.SCREEN_WIDTH, (1-const.MARGIN_ZB)*const.SCREEN_WIDTH)            
    #         zombie.rect.y = self.np_random.integers(0+const.MARGIN_ZB*const.SCREEN_HEIGHT, (1-const.MARGIN_ZB)*const.SCREEN_HEIGHT)                   
    #         zombie.z = max(min(zombie.z, (1-const.MARGIN) * const.SCREEN_Z), const.MARGIN * const.SCREEN_Z)
    #         self.zombie_list.add(zombie)

    def spawn_zombie_start(self, num_groups=2):  # ONLY FOR TRAINING num_groups=1
        # Define the areas where the zombies will be located
        group_areas = []
        group_zs = []
        current_time_seconds = int(time.time()*1000) 
        self._seed(current_time_seconds % 100000)

        for i in range(num_groups):
            # Random central position of the group
            x = self.np_random.integers(0+(const.MARGIN_ZB+const.SEPARATION/2)*const.SCREEN_WIDTH, (1-(const.MARGIN_ZB+const.SEPARATION/2))*const.SCREEN_WIDTH)            
            y = self.np_random.integers(0+(const.MARGIN_ZB+const.SEPARATION/2)*const.SCREEN_HEIGHT, (1-(const.MARGIN_ZB+const.SEPARATION/2))*const.SCREEN_HEIGHT)                   
            z = max(min(0, (1-(const.MARGIN)) * const.SCREEN_Z), (const.MARGIN) * const.SCREEN_Z)
            group_rect = pygame.Rect(x-(const.SEPARATION/2)*const.SCREEN_WIDTH, y-(const.SEPARATION/2)*const.SCREEN_HEIGHT, (const.SEPARATION)*const.SCREEN_WIDTH, (const.SEPARATION)*const.SCREEN_HEIGHT)
            group_areas.append(group_rect)  
            group_zs.append(z)     
           
        g=0
        for i in range(self.max_zombies):        
            zombie = Zombie(self.np_random)
            zombie.rect.x = self.np_random.integers(group_areas[g].x, group_areas[g].x+(const.SEPARATION)*const.SCREEN_WIDTH)            
            zombie.rect.y = self.np_random.integers(group_areas[g].y, group_areas[g].y+(const.SEPARATION)*const.SCREEN_HEIGHT)                   
            #zombie.rect.y = group_areas[g].y
            zombie.z = max(min(0, (1-(const.MARGIN)) * const.SCREEN_Z), (const.MARGIN) * const.SCREEN_Z)
            self.zombie_list.add(zombie)
            g+=1
            if g==num_groups:
                g=0


    # RSSH Bombs at Random Location at the start point
    def spawn_bomb_start(self):
        for i in range(self.max_bombs):                        
            bomb = Bomb(self.np_random)            
            bomb.rect.x = self.np_random.integers(0+const.MARGIN_ZB*const.SCREEN_WIDTH, (1-const.MARGIN_ZB)*const.SCREEN_WIDTH)            
            bomb.rect.y = self.np_random.integers(0+const.MARGIN_ZB*const.SCREEN_HEIGHT, (1-const.MARGIN_ZB)*const.SCREEN_HEIGHT)                     
            bomb.z = max(min(bomb.z, (1-const.MARGIN) * const.SCREEN_Z), const.MARGIN * const.SCREEN_Z)
            self.bomb_list.add(bomb)


    # actuate weapons
    def action_weapon(self, action, agent):
        if action == 5:  # RSSH: This action number must change if we include Z component
            if agent.is_knight:
                if agent.weapon_timeout > const.SWORD_TIMEOUT:
                    # make sure that the current knight doesn't have a sword already
                    if len(agent.weapons) == 0:
                        agent.weapons.add(Sword(agent))

            if agent.is_archer:
                if agent.weapon_timeout > const.ARROW_TIMEOUT:
                    # make sure that the screen has less arrows than allowable
                    if self.num_active_arrows < self.max_arrows:
                        agent.weapons.add(Arrow(agent))

    # move weapons
    def update_weapons(self):
        for agent in self.agent_list:
            for weapon in list(agent.weapons):
                weapon.update()

                if not weapon.is_active:
                    agent.weapons.remove(weapon)

    @property
    def num_active_arrows(self):
        num_arrows = 0
        for agent in self.agent_list:
            if agent.is_archer:
                num_arrows += len(agent.weapons)
        return num_arrows

    @property
    def num_active_swords(self):
        num_swords = 0
        for agent in self.agent_list:
            if agent.is_knight:
                num_swords += len(agent.weapons)
        return num_swords

    # RSSH Zombie Kills the Knight (also remove the sword): ZOMBIE DETECTED BY KNIGHT
    def zombie_hit_knight2(self):
        for knight in self.knight_list:
            for zombie in self.zombie_list:
                if (abs(zombie.z-knight.z)>const.Z_SPEED)or(abs(zombie.rect.x-knight.rect.x)>2*const.KNIGHT_SPEED)or(abs(zombie.rect.y-knight.rect.y)>2*const.KNIGHT_SPEED):
                    # No collision
                    continue

                self.zombie_list.remove(zombie)
                if zombie in self.zombie_list_seen:
                    nothing=1; 
                else:                    
                    self.zombie_list_seen.add(zombie)
                    zombie.image = get_image(os.path.join("img", "zombie.png"))
                # SEARCHING ENEMIES
                knight.score += 1
                if (knight.searching_state==0):
                    knight.searching_state = 1
                    knight.steps_from_enemy = 0
                    np.copyto(knight.first_target, zombie.vector_state)         
                
                print("A drone type 1 has detected an enemy")
                self.assign_targets() # RSSH: new target

    # RSSH Zombie Kills the Knight (also remove the sword): ZOMBIE DETECTED BY KNIGHT
    def zombie_hit_knight(self):
        for knight in self.knight_list:
            zombie_knight_list = pygame.sprite.spritecollide(
                 knight, self.zombie_list, False
            )

            for zombie in zombie_knight_list:
                if abs(zombie.z-knight.z)>const.Z_SPEED:
                    # No collision
                    continue

                self.zombie_list.remove(zombie)
                if zombie in self.zombie_list_seen:
                    nothing=1; 
                else:                    
                    self.zombie_list_seen.add(zombie)
                    zombie.image = get_image(os.path.join("img", "zombie.png"))
                # SEARCHING ENEMIES
                knight.score += 1
                if (knight.searching_state==0):
                    knight.searching_state = 1
                    knight.steps_from_enemy = 0
                    np.copyto(knight.first_target, zombie.vector_state) 

                print("A drone type 1 has detected an enemy")
                self.assign_targets() # RSSH: new target
             

    # RSSH  Zombie Kills the Archer: ZOMBIE DETECTED BY ARCHER
    def zombie_hit_archer2(self):
        for archer in self.archer_list:
            for zombie in self.zombie_list:
                if (abs(zombie.z-archer.z)>const.Z_SPEED)or(abs(zombie.rect.x-archer.rect.x)>2*const.ARCHER_SPEED)or(abs(zombie.rect.y-archer.rect.y)>2*const.ARCHER_SPEED):
                    # No collision
                    continue
                self.zombie_list.remove(zombie)
                if zombie in self.zombie_list_seen:
                    nothing=1; 
                else:                    
                    self.zombie_list_seen.add(zombie)
                    zombie.image = get_image(os.path.join("img", "zombie.png"))
                # SEARCHING ENEMIES
                archer.score += 1
                if (archer.searching_state==0):
                    archer.searching_state = 1 
                    archer.steps_from_enemy = 0
                    np.copyto(archer.first_target, zombie.vector_state) 

                print("A drone type 2 has detected an enemy")
                self.assign_targets() # RSSH: new target    

    # RSSH  Zombie Kills the Archer: ZOMBIE DETECTED BY ARCHER
    def zombie_hit_archer(self):
        for archer in self.archer_list:
            zombie_archer_list = pygame.sprite.spritecollide(
                 archer, self.zombie_list, False
            )

            for zombie in zombie_archer_list:
                if abs(zombie.z-archer.z)>const.Z_SPEED:
                    # No collision
                    continue
                self.zombie_list.remove(zombie)
                if zombie in self.zombie_list_seen:
                    nothing=1; 
                else:                    
                    self.zombie_list_seen.add(zombie)
                    zombie.image = get_image(os.path.join("img", "zombie.png"))
                # SEARCHING ENEMIES
                archer.score += 1
                if (archer.searching_state==0):
                    archer.searching_state = 1
                    archer.steps_from_enemy = 0                    
                    np.copyto(archer.first_target, zombie.vector_state) 

                print("A drone type 2 has detected an enemy")
                self.assign_targets() # RSSH: new target           
                

    # RSSH  Zombie Kills the Sword
    def sword_hit(self):
        for knight in self.knight_list:
            for sword in knight.weapons:
                zombie_sword_list = pygame.sprite.spritecollide(
                    sword, self.zombie_list, False
                )

                for zombie in zombie_sword_list:
                    if abs(zombie.z-sword.z)>const.Z_SPEED:
                        # No collision
                        continue
                    self.zombie_list.remove(zombie)
                    if zombie in self.zombie_list_seen:
                        nothing=1; 
                    else:                    
                        self.zombie_list_seen.add(zombie)
                    sword.knight.score += 1
                    self.assign_targets() # RSSH: new target
                    print("SWORD")

    # RSSH Zombie Kills the Arrow
    def arrow_hit(self):
        for agent in self.agent_list:
            if agent.is_archer:
                for arrow in list(agent.weapons):
                    zombie_arrow_list = pygame.sprite.spritecollide(
                        arrow, self.zombie_list, False
                    )
                    # For each zombie hit, remove the arrow, zombie and add to the score
                    for zombie in zombie_arrow_list:
                        if abs(zombie.z-arrow.z)>const.Z_SPEED:
                            # No collision
                            continue                        
                        agent.weapons.remove(arrow)
                        self.zombie_list.remove(zombie)
                        if zombie in self.zombie_list_seen:
                            nothing=1; 
                        else:
                            self.zombie_list_seen.add(zombie)
                        arrow.archer.score += 1
                        self.assign_targets() # RSSH: new target
                        print("ARROW")

    # RSSH Bomb Kills the Knight (also remove the sword): BOMB KILLS A KNIGHT
    def bomb_hit_knight(self):
        for knight in self.knight_list:
            bomb_knight_list = pygame.sprite.spritecollide(
                 knight, self.bomb_list, False
            )
            for bomb in bomb_knight_list:
                if abs(bomb.z-knight.z)>const.Z_SPEED:
                    # No collision
                    continue
                # knight.alive = False                    
                # knight.weapons.empty()
                # if knight.agent_name not in self.kill_list:
                #     self.kill_list.append(knight.agent_name)
                # self.knight_list.remove(knight)

                # agent_state = knight.vector_state
                # #agent_pos = np.expand_dims(agent_state[0:3], axis=0) # RSSH z

                knight.score -= 1.0               
                if (knight.searching_state==1):                
                    print("Un dron tipo 1 killed by bomb")
                gv.some_killed_agents = True     # EVAL            
                self.assign_targets() # RSSH: new target

    # RSSH  Bomb Kills the Archer: 
    def bomb_hit_archer(self):
        for archer in self.archer_list:
            bomb_archer_list = pygame.sprite.spritecollide(
                 archer, self.bomb_list, False
            )
            for bomb in bomb_archer_list:
                if abs(bomb.z-archer.z)>const.Z_SPEED:
                    # No collision
                    continue
                # archer.alive = False
                # self.archer_list.remove(archer)
                # if archer.agent_name not in self.kill_list:
                #     self.kill_list.append(archer.agent_name)
                # agent_state = archer.vector_state
                # #agent_pos = np.expand_dims(agent_state[0:3], axis=0) # RSSH z
                archer.score -= 1.0
                if (archer.searching_state==1):                   
                    print("Un dron tipo 2 killed by bomb")
                gv.some_killed_agents = True   # EVAL            

                self.assign_targets() # RSSH: new target

    # Zombie reaches the End of the Screen. We remove the zombie but the game is not over until all zombies disappear
    def test_zombie_success(self):
        run = True
        for zombie in self.zombie_list:
            if zombie.rect.y >= (1-const.MARGIN_ZB) * const.SCREEN_HEIGHT:                
                self.zombie_list.remove(zombie) # We remove the zombie and we do nto add it to zombie_list_seen  
                self.zombie_list_success.add(zombie) # We remove the zombie and we do nto add it to zombie_list_seen  


    # Zombie reaches the End of the Screen. We remove the zombie but the game is not over until all zombies disappear
    def zombie_endscreen_or_players_all_zombies(self, run):
        run = True
        if (len(self.zombie_list)==0)and((len(self.zombie_list_success)>0)):
            print("END ZOMBIE REACHS BOTTOM")
            gv.terminated_enemies_bottom =  True
            run = False
        elif (len(self.zombie_list)==0)and((len(self.zombie_list_success)==0)):
            print("END ALL ZOMBIES")
            gv.terminated_successfully = True   # EVAL
            run = False
        return run

    # RSSH all agent are dead
    def kill_all_players(self, run, knight_list, archer_list):
        if not knight_list and not archer_list:
            gv.terminated_killed_agents = True   # EVAL
            print("NO AGENTS")
            run = False
        return run
    
    # RSSH assign target to an agent: closest free zombie
    def assign_targets(self):
        # RSSH: given an agent it assigns closest enemy/zombie
        if len(self.zombie_list)==0:
            return
        vector_state = self.get_vector_state()
        state = vector_state[self.num_archers+self.num_knights+self.max_swords+self.max_arrows:, -5:]  # No agents
        all_zombie_pos = state[0:len(self.zombie_list), 0:3].copy()  # RSSH z     
        all_zombie_pos_state = state[0:len(self.zombie_list), :].copy()  # RSSH z      
        
        distances = np.ones([len(self.agent_list),len(self.zombie_list)])*1000.0
        num_a=0
        for agent in self.agent_list:
            if (agent.alive==False):
                continue
            # get the agent position
            agent_state = agent.vector_state
            agent_pos = np.expand_dims(agent_state[0:3], axis=0) # RSSH z
            
            for n in range(len(self.zombie_list)):        
                distances[num_a][n] = self.DistQ2(all_zombie_pos[n],agent_pos[0],self.GeneralMatrix)
            num_a+=1
        
        for n in range(len(self.agent_list)):
            targets_ind = np.unravel_index(np.argmin(distances, axis=None), distances.shape)
            if (self.agent_list[targets_ind[0]].correction==0):            ## Only update target if not correction
                np.copyto(self.agent_list[targets_ind[0]].target, all_zombie_pos_state[targets_ind[1]])
                self.agent_list[targets_ind[0]].num_target=targets_ind[1]      
                distances[targets_ind[0],:]=1000          # Not select this agent
                if (len(self.agent_list) <= len(self.zombie_list)):#and(distances[targets_ind[0],targets_ind[1]]<2.0):
                    distances[:,targets_ind[1]]=1000    # Not select this enemy

            num_a+=1

    #checks whether an agent is alive and close to its target, adjusting the agent correction if the distance is less than a specified threshold.
    def test_corrections_Q(self,agent):
        if (agent.alive==False):
            return
        if (agent.correction==0):
            return
        agent_state = agent.vector_state
        target_state = agent.target
        agent_pos = agent_state[0:3]
        target_pos = target_state[0:3]

        distance = self.DistQ2(target_pos, agent_pos, self.GeneralMatrix)

        if (distance<3.0/const.M):
            agent.correction=0
            self.assign_targets()            


    # RSSH correct the target to avoid a bomb
    def target_correction_Q(self,agent,action_f):
        vector_state = self.get_vector_state()
        # get the agent position
        agent_state = agent.vector_state
        agent_pos = agent_state[0:3]
    
        target_state = agent.target
        target_pos = target_state[0:3]

        if (action_f==1)or(action_f==11):
            x_new_target=0
            y_new_target=-4*const.R
        elif (action_f==2)or(action_f==22):
            x_new_target=0
            y_new_target=4*const.R
        elif (action_f==3)or(action_f==33):
            x_new_target=-4*const.R
            y_new_target=0
        elif (action_f==4)or(action_f==44):
            x_new_target=4*const.R
            y_new_target=0

        agent.target[0]=agent_pos[0]+x_new_target
        agent.target[0] = max(min(agent.target[0], (1-const.MARGIN) * 1.0), const.MARGIN * 1.0)            
        agent.target[1]=agent_pos[1]+y_new_target
        agent.target[1] = max(min(agent.target[1], (1-const.MARGIN) *  1.0), const.MARGIN *1.0)
        agent.target[2]=agent_pos[2]    
        #agent.angle =self.ComputeAngle(x_new_target,y_new_target)
        #print(agent.target)
        agent.correction=1
        #print(agent.target)
 
    # checks if the agent is alive and close to the target, adjusting the agent correction if the distance is less than half the `const.R` radius.
    def test_corrections(self,agent):
        if (agent.alive==False):
            return
        if (agent.correction==0):
            return
        agent_state = agent.vector_state
        target_state = agent.target
        agent_pos = agent_state[0:3]
        target_pos = target_state[0:3]
        distance = np.linalg.norm(target_pos-agent_pos, axis=0, keepdims=True)  /np.sqrt(3)
        if (distance<const.R/2.0):
        #if (distance<const.R):
            agent.correction=0
            self.assign_targets()            
            #print("LLEGO")

    # RSSH correct the target to avoid a bomb
    def target_correction(self,agent, bomb_ind):
        #print("NEW TARGET")
        vector_state = self.get_vector_state()
        # get the agent position
        agent_state = agent.vector_state
        agent_pos = agent_state[0:3]
       
        # BOMBS
        state_closest_bomb = vector_state[self.num_archers+self.num_knights+self.max_swords+self.max_arrows+self.max_zombies+bomb_ind, -5:]  # No agents
        closest_bomb_pos = state_closest_bomb[0:3]  # RSSH z

        #print(agent.target)
        # get relative positions
        rel_pos_bomb = closest_bomb_pos - agent_pos        
        # get norm of relative distance
        module = np.linalg.norm(rel_pos_bomb, axis=0, keepdims=True) #/ np.sqrt(3)

        n=self.np_random.integers(0,1)
        if (n==0): # TURN 90 TO RIGTH
        #if (1): # TURN 90 TO RIGTH
            x_new_target = const.R * rel_pos_bomb[1]/module
            y_new_target = const.R * (-1)*rel_pos_bomb[0]/module
            #agent.angle +=10
        else: # TURN 90 TO LEFT
            x_new_target = const.R * (-1)*rel_pos_bomb[1]/module
            y_new_target = const.R * rel_pos_bomb[0]/module
            #agent.angle -=10

        agent.target[0]=agent_pos[0]+x_new_target
        agent.target[0] = max(min(agent.target[0], (1-const.MARGIN) * 1.0), const.MARGIN * 1.0)            
        agent.target[1]=agent_pos[1]+y_new_target
        agent.target[1] = max(min(agent.target[1], (1-const.MARGIN) *  1.0), const.MARGIN *1.0)
        agent.target[2]=agent_pos[2]    
        #agent.angle =self.ComputeAngle(x_new_target,y_new_target)
        #print(agent.target)
        agent.correction=1
        #print(agent.target)   


    # constructs a representation of the environment for an agent: first, it adjusts the positions of the agent and the target in an array, and then generates 
    # a vectorized state that includes information about other elements in relation to the agent, such as zombies and nearby bombs.
    def observe(self, agent):
        if not self.vector_state:
            # RSSH: NO UPDATED FOR Z COMPONENT
            #screen = pygame.surfarray.pixels3d(self.screen)
            #print(screen)
            i = self.agent_name_mapping[agent]
            agent_obj = self.agent_list[i]
            #agent_position = (agent_obj.rect.x, agent_obj.rect.y)

            state = self.GeneralMatrix.copy()
            
            # Add Target()
            
            #target_pos = agent_obj.target
            target_pos = agent_obj.first_target
            #print(target_pos)

            target_pos = target_pos[0:3]
            target_pos = target_pos * const.M
            bip_t = target_pos.astype(int)
            # SEARCHING ENEMIES
            #state[bip_t[0]][bip_t[1]][0]=1.0            

            #lim_for = min(agent_obj.CountVisitedCells, int(const.VISITED_CELLS/2))
            lim_for = agent_obj.CountVisitedCells
            for n in range(lim_for):
                state[agent_obj.VisitedCells[n][0]][agent_obj.VisitedCells[n][1]][0]=-1                

            # AddAgent(state)
            agent_pos = agent_obj.vector_state
            agent_pos = agent_pos[0:3]
            agent_pos = agent_pos * const.M
            bip_a = agent_pos.astype(int)    
            #state[bip_a[0]][bip_a[1]][0]=-1         
            
            if not agent_obj.alive:
               #cropped = np.ones((const.ObsM, const.ObsM, 1), dtype=np.uint8) * 0
                cropped = np.ones((const.ObsM, const.ObsM, 1), dtype=np.float32) * -1.0

            else:
                min_x = bip_a[0] - int(const.ObsM/2)
                max_x = bip_a[0] + int(const.ObsM/2)
                min_y = bip_a[1] - int(const.ObsM/2)
                max_y = bip_a[1] + int(const.ObsM/2)
                lower_y_bound = max(min_y, 0)
                upper_y_bound = min(max_y, const.M)
                lower_x_bound = max(min_x, 0)
                upper_x_bound = min(max_x, const.M)
                startx = lower_x_bound - min_x
                starty = lower_y_bound - min_y
                endx = int(const.ObsM) + upper_x_bound - max_x
                endy = int(const.ObsM) + upper_y_bound - max_y
                #cropped = np.ones((const.ObsM, const.ObsM, 1), dtype=np.uint8) * 0
                cropped = np.ones((const.ObsM, const.ObsM, 1), dtype=np.float32) * -1.0

                cropped[startx:endx, starty:endy, :] = state[
                    lower_x_bound:upper_x_bound, lower_y_bound:upper_y_bound, :
                 ]

           #  RSSH: fill with 1-distances 
            bip_tt = bip_t                
            point_orig=np.array([bip_a[0]-int(const.ObsM/2),bip_a[1]-int(const.ObsM/2),bip_a[2]])
            for n in range(endx-startx):
                x_c = n+startx
                #print(x_c)
                for m in range(endy-starty):
                    y_c = m+starty
                    #print(y_c)                    
                    if (cropped[x_c][y_c]==-1.0):
                        continue

                    point = point_orig.copy()
                    point[0] += x_c
                    point[1] += y_c
                    
                    difference = point-bip_tt 
                  

                    dist = abs(difference[0])+abs(difference[1])+abs(difference[2])  
                    cropped[x_c][y_c]=1.0-(dist/const.M)

            state = cropped
            state = np.swapaxes(state, 1, 0)
            agent_obj.obs = state

            return state

        else:
            # get the agent
            agent = self.agent_list[self.agent_name_mapping[agent]]

            # get the agent position
            agent_state = agent.vector_state
            agent_pos = np.expand_dims(agent_state[0:3], axis=0) # RSSH z

            # get vector state of everything
            vector_state = self.get_vector_state()
            state = vector_state[:, -5:]  # RSSH z
            is_dead = np.sum(np.abs(state), axis=1) == 0.0
            all_ids = vector_state[:, :-5]  # RSSH z
            all_pos = state[:, 0:3]  # RSSH z
            all_ang = state[:, 3:5]  # RSSH z

            # get relative positions
            rel_pos = all_pos - agent_pos

            # get norm of relative distance
            norm_pos = np.linalg.norm(rel_pos, axis=1, keepdims=True) / np.sqrt(3)

            # kill dead things
            all_ids[is_dead] *= 0
            all_ang[is_dead] *= 0
            rel_pos[is_dead] *= 0
            norm_pos[is_dead] *= 0

            # combine the typemasks, positions and angles
            state = np.concatenate([all_ids, norm_pos, rel_pos, all_ang], axis=-1)

            # get the agent state as absolute vector
            # typemask is one longer to also include norm_pos
            if self.use_typemasks:
                typemask = np.zeros(self.typemask_width + 1)
                typemask[-2] = 1.0
            else:
                typemask = np.array([0.0])
            agent_state = agent.vector_state
            agent_state = np.concatenate([typemask, agent_state], axis=0)
            agent_state = np.expand_dims(agent_state, axis=0)


            # RSSH: agents state
            all_agents_state = state[0:self.num_archers+self.num_knights+self.max_swords+self.max_arrows,:]
            
            # RSSH: target zombie state
            target_state = agent.target
            target_pos = target_state[0:3]
            distance = np.linalg.norm(target_pos-agent_pos[0], axis=0, keepdims=True)  /np.sqrt(3)            
            state_target = np.concatenate([distance, target_state], axis=0)
            state_target = np.expand_dims(state_target, axis=0)
            state_z = np.concatenate([all_agents_state, state_target], axis=0)

            # RSSH: bomb state
            #print(state.shape)
            all_bombs_state = state[self.num_archers+self.num_knights+self.max_swords+self.max_arrows+self.max_zombies:,:]
            #print(all_bombs_state)
            all_bomb_pos = all_bombs_state[:, 1:4]  # RSSH z
            # get relative positions
            rel_pos_bomb = all_bomb_pos - agent_pos        
            # get norm of relative distance
            norm_pos_bomb = np.linalg.norm(rel_pos_bomb, axis=1, keepdims=True) / np.sqrt(3)        
            closest_bomb = np.argmin(norm_pos_bomb)
            closest_bomb_state = state[self.num_archers+self.num_knights+self.max_swords+self.max_arrows+self.max_zombies+closest_bomb,:]
            closest_bomb_state = np.expand_dims(closest_bomb_state, axis=0)

            # prepend agent state to the observation
            state = np.concatenate([agent_state, state_z], axis=0)
            #state = np.concatenate([agent_state, state_target], axis=0)
            if self.sequence_space:
                # remove pure zero rows if using sequence space
                state = state[~np.all(state == 0, axis=-1)]            

            return state


       # returns an observation of the global environment, where a state matrix representing the position of zombies and agents is generated.  
    def state(self):
        """Returns an observation of the global environment."""
        if not self.vector_state:
            state = self.GeneralMatrix.copy()
            for zombie in self.zombie_list:
                zombie_pos = zombie.vector_state
                zombie_pos = zombie_pos[0:3]
                zombie_pos = zombie_pos * const.M
                bip = zombie_pos.astype(int)    
                state[bip[0]][bip[1]]=1.0

            # AddAgents(state)
            for agent in self.agent_list:
                agent_pos = agent.vector_state
                agent_pos = agent_pos[0:3]
                agent_pos = agent_pos * const.M
                bip = agent_pos.astype(int)    
                state[bip[0]][bip[1]]=-0.5


            state = np.rot90(state, k=3)
            state = np.fliplr(state)
        else:
            state = self.get_vector_state()

        return state


    # generates a vectorized state of the environment, including information about agents, weapons, zombies and bombs present in the game
    def get_vector_state(self):
        state = []
        typemask = np.array([])

        # handle agents
        for agent_name in self.possible_agents:
            if agent_name not in self.dead_agents:
                agent = self.agent_list[self.agent_name_mapping[agent_name]]

                if self.use_typemasks:
                    typemask = np.zeros(self.typemask_width)
                    if agent.is_archer:
                        typemask[1] = 1.0
                    elif agent.is_knight:
                        typemask[2] = 1.0

                vector = np.concatenate((typemask, agent.vector_state), axis=0)
                state.append(vector)
            else:
                state.append(np.zeros(self.vector_width))

        # handle swords
        for agent in self.agent_list:
            if agent.is_knight:
                for sword in agent.weapons:
                    if self.use_typemasks:
                        typemask = np.zeros(self.typemask_width)
                        typemask[4] = 1.0

                    vector = np.concatenate((typemask, sword.vector_state), axis=0)
                    state.append(vector)

        # handle empty swords
        state.extend(
            repeat(
                np.zeros(self.vector_width),
                self.num_knights - self.num_active_swords,
            )
        )

        # handle arrows
        for agent in self.agent_list:
            if agent.is_archer:
                for arrow in agent.weapons:
                    if self.use_typemasks:
                        typemask = np.zeros(self.typemask_width)
                        typemask[3] = 1.0

                    vector = np.concatenate((typemask, arrow.vector_state), axis=0)
                    state.append(vector)

        # handle empty arrows
        state.extend(
            repeat(
                np.zeros(self.vector_width),
                self.max_arrows - self.num_active_arrows,
            )
        )

        # RSSH handle SEEN zombies
        #for zombie in self.zombie_list_seen:
        for zombie in self.zombie_list:
            if self.use_typemasks:
                typemask = np.zeros(self.typemask_width)
                typemask[0] = 1.0

            vector = np.concatenate((typemask, zombie.vector_state), axis=0)
            state.append(vector)

        #RSSH handle empty zombies
        state.extend(
            repeat(
                np.zeros(self.vector_width),
                self.max_zombies - len(self.zombie_list),
            )
        )

        # RSSH handle BOMBS
        for bomb in self.bomb_list:
            if self.use_typemasks:
                typemask = np.zeros(self.typemask_width)
                typemask[0] = 1.0

            vector = np.concatenate((typemask, bomb.vector_state), axis=0)
            state.append(vector)

        #RSSH handle empty bombs
        state.extend(
            repeat(
                np.zeros(self.vector_width),
                self.max_bombs - len(self.bomb_list),
            )
        )

        return np.stack(state, axis=0)

     # executes a step in the game environment based on the action provided for the selected agent
    def step(self, action):        
        # check if the particular agent is done
        if (
            self.terminations[self.agent_selection]
            or self.truncations[self.agent_selection]
        ):
            self._was_dead_step(action)
            return
    
        # agent_list : list of agent instance indexed by number
        # agent_name_mapping: dict of {str, idx} for agent index and name
        # agent_selection : str representing the agent name
        # agent: agent instance
        agent_index = self.agent_name_mapping[self.agent_selection]
        agent = self.agent_list[self.agent_name_mapping[self.agent_selection]]

        # cumulative rewards from previous iterations should be cleared
        self._cumulative_rewards[self.agent_selection] = 0
        agent.score = 0

        # RSSH: 
        vector_state = self.get_vector_state()
        # ZOMBIES
        # get the agent position
        agent_state = agent.vector_state
        
        #target_state = agent.target
        target_state = agent.first_target
        
        agent_pos = np.expand_dims(agent_state[0:3], axis=0) # RSSH z
        target_pos = np.expand_dims(target_state[0:3], axis=0) # RSSH z
        norm_pos = np.linalg.norm(target_pos - agent_pos, axis=1, keepdims=True) / np.sqrt(3)        
        score_target = np.min(norm_pos)        
        
        # BOMBS
        state = vector_state[self.num_archers+self.num_knights+self.max_swords+self.max_arrows+self.max_zombies:, -5:]  # No agents
        all_bomb_pos = state[:, 0:3]  # RSSH z
        # get relative positions
        rel_pos_bomb = all_bomb_pos - agent_pos        
        # get norm of relative distance
        #norm_pos_bomb = np.linalg.norm(rel_pos_bomb, axis=1, keepdims=True) / np.sqrt(3)  
        #closest_bomb_1 = np.argmin(norm_pos_bomb)      

        score = score_target
       
       
        x_bk = agent.rect.x
        y_bk = agent.rect.y
        z_bk = agent.z
        angle_bk = agent.angle

        # RSSH: before coordinates in the GeneralMatrix # SEARCHING ENEMIES
        agent_state = agent_state[0:3]
        agent_state = agent_state * const.M
        bip_before = agent_state.astype(int)    

        agent.steps_from_enemy += 1.0
        # ONLY FOR TESTING
        if (agent.steps_from_enemy > 50) and (agent.searching_state==1):
            agent.searching_state = 0
            print("SEARCHING AGAIN")

        M1 = 5
        #if len(self.zombie_list_seen)==0:
        if agent.searching_state==0:            
        #if (1):
            for n in range(M1):  
                for m in range(M1):  
                    self.GeneralMatrix[bip_before[0]+n-1][bip_before[1]+m-1][0]= -1.0

        if agent.searching_state==0:            
            gv.num_cycles_searching0+=1            
        else:
            gv.num_cycles_searching1+=1            

        # print(bip_before)        
        # print(self.GeneralMatrix[bip_before[0]][bip_before[1]][0])

        state = self.GeneralMatrix.copy()

        # VISITED CELLS
        # lim_for = agent.CountVisitedCells
        # for n in range(lim_for):
        #     state[agent.VisitedCells[n][0]][agent.VisitedCells[n][1]][0]=-1  


        # RSSH
        action2 = np.argmax(action)
        action_f = action2 + 1
        
        shadow = self.Shadow(target_pos[0],agent_pos[0],state)
        #print(shadow)

        # # RSSH: Check if blocked and modify the action_f
        count=0
        #print(bip_before)
        # for n in range(const.VISITED_CELLS):                        
        #     #print(agent.VisitedCells[n])
        #     if np.array_equal(bip_before, agent.VisitedCells[n]):       
        #         count+=1                  
        # if (count>=4)and(shadow==0):
        #     if (action_f==1)or(action_f==2):
        #         if (agent_pos[0][0]>target_pos[0][0]):
        #             action_f=3
        #         else:
        #             action_f=4
        #     elif (action_f==3)or(action_f==4):
        #         if (agent_pos[0][1]>target_pos[0][1]):
        #             action_f=1
        #         else:
        #             action_f=2                                                  

        # if (count>=4)and(shadow==1):
        #     #print(action_f)
        #     if (action_f==1)or(action_f==2):
        #         if (agent_pos[0][0]>target_pos[0][0]):
        #             action_f=33                 
        #         else:
        #             action_f=44                   
        #     elif (action_f==3)or(action_f==4):
        #         if (agent_pos[0][1]>target_pos[0][1]):
        #             action_f=11                    
        #         else:
        #             action_f=22                                
     
        ###################### INITIAL SEARCH #######################
        #if len(self.zombie_list_seen)==0:      
        # if agent.searching_state == 0:
        #     M1=5
        #     action_f=1
        #     if (self.GeneralMatrix[bip_before[0]][bip_before[1]-M1][0]==-1.0):
        #         action_f=2
        #         if (self.GeneralMatrix[bip_before[0]][bip_before[1]+M1][0]==-1.0):
        #             if (agent_index==0):
        #                 action_f=3
        #                 if (self.GeneralMatrix[bip_before[0]-M1][bip_before[1]][0]==-1.0):
        #                     action_f=4
        #             else:
        #                 action_f=4
        #                 if (self.GeneralMatrix[bip_before[0]+M1][bip_before[1]][0]==-1.0):
        #                     action_f=3
        if agent.searching_state == 0:
            M1=5
            if (agent_index==1):
                action_f=3
                if (self.GeneralMatrix[bip_before[0]-M1][bip_before[1]][0]==-1.0):
                    action_f=1
                    if (self.GeneralMatrix[bip_before[0]][bip_before[1]-M1][0]==-1.0):
                        action_f=2
                        if (self.GeneralMatrix[bip_before[0]][bip_before[1]+M1][0]==-1.0):
                            action_f=4      

            else:
                action_f=4
                if (self.GeneralMatrix[bip_before[0]+M1][bip_before[1]][0]==-1.0):                              
                    action_f=1
                    if (self.GeneralMatrix[bip_before[0]][bip_before[1]-M1][0]==-1.0):
                        action_f=2
                        if (self.GeneralMatrix[bip_before[0]][bip_before[1]+M1][0]==-1.0):
                            action_f=3 

                          
        ###################### INITIAL SEARCH #######################     

        score = self.DistQ(target_pos[0],agent_pos[0],state)
        agent.score += score 


        # Execute action
        #print(self._agent_selector.is_last())              
        out_of_bounds = agent.update(action_f)

        agent_state = agent.vector_state
        agent_pos = np.expand_dims(agent_state[0:3], axis=0) # RSSH z

        # BOMBS get relative positions
        rel_pos_bomb = all_bomb_pos - agent_pos        
        # get norm of relative distance
        norm_pos_bomb = np.linalg.norm(rel_pos_bomb, axis=1, keepdims=True) / np.sqrt(3)  

        x_comp=int(agent_pos[0][0]*const.M)
        y_comp=int(agent_pos[0][1]*const.M) 
        #print(state[x_comp][y_comp])
        #print(self.GeneralMatrix[x_comp][y_comp])
        if (1): 
            # ZOMBIES
            #target_state = agent.target
            target_state = agent.first_target

            target_pos = np.expand_dims(target_state[0:3], axis=0) # RSSH z            
            norm_pos = np.linalg.norm(target_pos - agent_pos, axis=1, keepdims=True) / np.sqrt(3)        
            score_target = np.min(norm_pos)        
            score = score_target

            score = self.DistQ(target_pos[0],agent_pos[0],state)           

            agent.score -= score            
            # print("--AFTER--")
            # print(score_after)
            # print(1-score)            

        else:
            agent.rect.x = x_bk
            agent.rect.y = y_bk                
            agent.z = z_bk
            agent.angle = angle_bk     
            score = self.DistQ(target_pos[0],agent_pos[0],state)
            agent.score -= score  

        #print(agent.score) 

        #RSSH: Test the corrections
        self.test_corrections_Q(agent)

        # RSSH: After coordinates in the GeneralMatrix
        agent_state = agent_state[0:3]
        agent_state = agent_state * const.M
        bip_after = agent_state.astype(int) 

        # RSSH: Update visited cels
        if not np.array_equal(bip_before, bip_after):                         
            agent.VisitedCells[agent.CountVisitedCells] = [bip_before[0],bip_before[1],bip_before[2]]            
            agent.CountVisitedCells += 1
            if (agent.CountVisitedCells >= const.VISITED_CELLS):
                agent.CountVisitedCells = 0

        # RSSH: manage inactive steps
        if (agent.inactive_steps==0):
            agent.pos_initial_inactive_steps = agent_pos        


        # check for out of bounds death
        if self.line_death and out_of_bounds:
            agent.alive = False
            if agent in self.archer_list:
                self.archer_list.remove(agent)
            else:
                agent.weapons.empty()
                self.knight_list.remove(agent)
            self.kill_list.append(agent.agent_name)
            #print("MATAR")

        # Do these things once per cycle
        if self._agent_selector.is_last():

            # RSSH: The Archer hits zombie
            self.zombie_hit_archer2()
            self.zombie_hit_archer()        

            # RSSH: The knight hits zombie
            self.zombie_hit_knight2()
            self.zombie_hit_knight()

            # RSSH: Bomb kills an archer
            if self.killable_archers:
                self.bomb_hit_archer()    

            # RSSH: Bomb Kills the Knight
            if self.killable_knights:
                self.bomb_hit_knight()               

            self.test_zombie_success()

            # update some zombies
            for zombie in self.zombie_list:
                zombie.update()
            # update some bomb
            for bomb in self.bomb_list:
                bomb.update()

            # RSSH Zombie movements
            #if len(self.zombie_list_seen) > 0:
            #   self.movement_zombie()                

            if self.screen is not None:
                self.draw()

            self.check_game_end()
            self.frames += 1            

        #print(self.run)
        terminate = not self.run
        truncate = self.frames >= self.max_cycles
        if (truncate):
            print("END CYCLES")
            gv.terminated_max_cycles = True  # EVAL

        #print(self.frames)
        #print(self.max_cycles)
        self.terminations = {a: terminate for a in self.agents}
        self.truncations = {a: truncate for a in self.agents}
        #print(self.terminations)

        # manage the kill list
        if self._agent_selector.is_last():
            # start iterating on only the living agents
            _live_agents = self.agents[:]
            for k in self.kill_list:
                # kill the agent
                _live_agents.remove(k)
                # set the termination for this agent for one round
                self.terminations[k] = True
                # add that we know this guy is dead
                self.dead_agents.append(k)
            
            # reset the kill list
            self.kill_list = []
            
            # reinit the agent selector with existing agents
            self._agent_selector.reinit(_live_agents)

        #print(self.terminations)

        # if there still exist agents, get the next one
        if len(self._agent_selector.agent_order):
            self.agent_selection = self._agent_selector.next()

        self._clear_rewards()
        next_agent = self.agent_list[self.agent_name_mapping[self.agent_selection]]
        self.rewards[self.agent_selection] = next_agent.score

        self._accumulate_rewards()
        self._deads_step_first()

        if self.render_mode == "human":
            self.render()


    # Responsible for rendering and displaying graphical elements on the game screen, such as walls, floor patches, bombs, zombies, agents (archers and knights)
    # with additional information such as position on the Z-axis, and targets represented by a visual marker.
    def draw(self):
        self.screen.fill((66, 40, 53))
        self.screen.blit(self.left_wall, self.left_wall.get_rect())
        self.screen.blit(self.right_wall, self.right_wall_rect)
        self.screen.blit(self.floor_patch1, (500, 500))
        self.screen.blit(self.floor_patch2, (900, 30))
        self.screen.blit(self.floor_patch3, (150, 430))
        self.screen.blit(self.floor_patch4, (300, 50))
        self.screen.blit(self.floor_patch1, (1000, 250))
        pygame.font.init() # AMM - Inicialization de pygame.font (cambiar ubicacion?)
        font = pygame.font.Font(None, 22) # AMM - Definition of font
 
        # draw all the bombs
        self.bomb_list.draw(self.screen)
        for bomb in self.bomb_list:
            # AMM - Display the Z position of the player or zombie
            z_text = font.render(f"Z: {bomb.z}", True, (255, 255, 255)) # Font rendering for Z
            self.screen.blit(z_text, (bomb.rect.x, bomb.rect.y - 20))  # Adjust the position of the text as required

        # draw all the sprites
        self.zombie_list.draw(self.screen)
        for zombie in self.zombie_list:
            # AMM - Display the Z position of the player or zombie
            z_text = font.render(f"Z: {zombie.z}", True, (255, 255, 255)) # Font rendering for Z
            self.screen.blit(z_text, (zombie.rect.x, zombie.rect.y - 20))  # Adjust the position of the text as required

        self.zombie_list_seen.draw(self.screen) # RSSH
        for zombie in self.zombie_list_seen:
            # AMM - Display the Z position of the player or zombie
            z_text = font.render(f"Z: {zombie.z}", True, (255, 255, 255)) # Font rendering for Z
            self.screen.blit(z_text, (zombie.rect.x, zombie.rect.y - 20))  # Adjust the position of the text as required

        num_a=0
        for agent in self.agent_list:
            if (agent.alive):
                agent.weapons.draw(self.screen)
                # AMM - Display the Z position of the player or zombie
                z_text = font.render(f"Z: {agent.z}", True, (255, 255, 255)) # Font rendering for Z
                self.screen.blit(z_text, (agent.rect.x, agent.rect.y - 20))  # Adjust the position of the text as required

                if (num_a==0):
                    z_text = font.render(f"o", True, (0, 0, 0)) # Font rendering for Z
                else:
                    z_text = font.render(f"o", True, (255, 10, 10)) # Font rendering for Z                    
                
                #self.screen.blit(z_text, (agent.target[0]*const.SCREEN_WIDTH, agent.target[1]*const.SCREEN_HEIGHT))  # Adjust the position of the text as required
                self.screen.blit(z_text, (agent.first_target[0]*const.SCREEN_WIDTH, agent.first_target[1]*const.SCREEN_HEIGHT))  # Adjust the position of the text as required

                num_a+=1


        self.archer_list.draw(self.screen)
        self.knight_list.draw(self.screen)

  
    # initializes and displays the game using Pygame, configuring the display according to the specified rendering mode. 
    def render(self):
        if self.render_mode is None:
            gymnasium.logger.warn(
                "You are calling render method without specifying any render mode."
            )
            return

        if self.screen is None:
            pygame.init()

            if self.render_mode == "human":
                self.screen = pygame.display.set_mode(
                    [const.SCREEN_WIDTH, const.SCREEN_HEIGHT]
                )
                pygame.display.set_caption("FaRADAI project")
            elif self.render_mode == "rgb_array":
                self.screen = pygame.Surface((const.SCREEN_WIDTH, const.SCREEN_HEIGHT))

        self.draw()

        observation = np.array(pygame.surfarray.pixels3d(self.screen))
        if self.render_mode == "human":
            pygame.display.flip()
            self.clock.tick(self.metadata["render_fps"])
        return (
            np.transpose(observation, axes=(1, 0, 2))
            if self.render_mode == "rgb_array"
            else None
        )



    def close(self):
        if self.screen is not None:
            pygame.quit()
            self.screen = None


     # Check if the zombies has reached the End of the Screen
    def check_game_end(self):
      
        # All the zombies must reach the end of the screen to finish the game changed
        self.run = self.zombie_endscreen_or_players_all_zombies(self.run)

        # Bombs Kills all Players
        self.run = self.kill_all_players(self.run, self.knight_list, self.archer_list)

        
    # Reiniciates the game, reseating all variables like agents, enemies, bombs... to the initial parameters
    def reinit(self):
        # Dictionaries for holding new players and their weapons
        self.archer_dict = {}
        self.knight_dict = {}

        # Game Variables
        self.score = 0
        self.run = True
        self.zombie_spawn_rate = 0
        self.knight_player_num = self.archer_player_num = 0

        # Creating Sprite Groups
        self.zombie_list = pygame.sprite.Group()
        # RSSH
        self.zombie_list_success = pygame.sprite.Group()        
        self.zombie_list_seen = pygame.sprite.Group()        
        self.archer_list = pygame.sprite.Group()
        self.knight_list = pygame.sprite.Group()
        self.bomb_list = pygame.sprite.Group()

        # agent_list is a list of instances
        # agents is s list of strings
        self.agent_list = []
        self.agents = []
        self.dead_agents = []        

        for i in range(self.num_archers):
            name = "dron2_" + str(i)
            self.archer_dict[f"dron2{self.archer_player_num}"] = Archer(
                agent_name=name
            )
            #self.archer_dict[f"dron2{self.archer_player_num}"].rect.x = self.np_random.integers(0+const.MARGIN*2.0*const.SCREEN_WIDTH, (1-const.MARGIN*2.0)*const.SCREEN_WIDTH)            
            #self.archer_dict[f"dron2{self.archer_player_num}"].rect.y = self.np_random.integers(0+const.MARGIN*2.0*const.SCREEN_HEIGHT, (1-const.MARGIN*2.0)*const.SCREEN_HEIGHT)                    
            self.archer_dict[f"dron2{self.archer_player_num}"].rect.x = ((1-const.MARGIN)*const.SCREEN_WIDTH) - 50
            self.archer_dict[f"dron2{self.archer_player_num}"].rect.y = (1-const.MARGIN)*const.SCREEN_HEIGHT - 2          


            self.archer_list.add(self.archer_dict[f"dron2{self.archer_player_num}"])
            self.agent_list.append(self.archer_dict[f"dron2{self.archer_player_num}"])

            self.archer_dict[f"dron2{self.archer_player_num}"].define_ini()
            if i != self.num_archers - 1:
                self.archer_player_num += 1

        for i in range(self.num_knights):
            name = "dron1_" + str(i)
            self.knight_dict[f"dron1{self.knight_player_num}"] = Knight(
                agent_name=name
            )

            #self.knight_dict[f"dron1{self.knight_player_num}"].rect.x = self.np_random.integers(0+const.MARGIN*2.0*const.SCREEN_WIDTH, (1-const.MARGIN*2.0)*const.SCREEN_WIDTH)            
            #self.knight_dict[f"dron1{self.knight_player_num}"].rect.y = self.np_random.integers(0+const.MARGIN*2.0*const.SCREEN_HEIGHT, (1-const.MARGIN*2.0)*const.SCREEN_HEIGHT)                                 
            self.knight_dict[f"dron1{self.knight_player_num}"].rect.x = (const.MARGIN)*const.SCREEN_WIDTH - 2
            self.knight_dict[f"dron1{self.knight_player_num}"].rect.y = (1-const.MARGIN)*const.SCREEN_HEIGHT - 2


            self.knight_list.add(self.knight_dict[f"dron1{self.knight_player_num}"])
            self.agent_list.append(self.knight_dict[f"dron1{self.knight_player_num}"])

            self.knight_dict[f"dron1{self.knight_player_num}"].define_ini()
            if i != self.num_knights - 1:
                self.knight_player_num += 1

        self.agent_name_mapping = {}
        a_count = 0
        for i in range(self.num_archers):
            a_name = "dron2_" + str(i)
            self.agents.append(a_name)
            self.agent_name_mapping[a_name] = a_count
            a_count += 1
        for i in range(self.num_knights):
            k_name = "dron1_" + str(i)
            self.agents.append(k_name)
            self.agent_name_mapping[k_name] = a_count
            a_count += 1

        if self.render_mode is not None:
            self.render()
        else:
            self.screen = pygame.Surface((const.SCREEN_WIDTH, const.SCREEN_HEIGHT))

        # RSSH Creation of all zombies
        self.spawn_zombie_start()
        # RSSH Creation of all bombs
        self.spawn_bomb_start()


        self.frames = 0

        ## MATRIX FOR STATES MANAGEMENT
        self.GeneralMatrix *= 0

        # FILL General Matrix WITH LIMITS
        for i in range(const.M):
            for j in range(const.M):
                #for k in range(const.M):
                    if (i<=int(const.MARGIN*const.M))or(i>=int((1-const.MARGIN)*const.M))or(j<=int(const.MARGIN*const.M))or(j>=int((1-const.MARGIN)*const.M)):                        
                        self.GeneralMatrix[i][j][0]=-1.0

        # # Add Bombs(state) and contors
        for bomb in self.bomb_list:
            bomb_pos = bomb.vector_state
            bomb_pos = bomb_pos[0:3]
            bomb_pos = bomb_pos * const.M
            bip = bomb_pos.astype(int)            
            off = int(const.R*const.M)            
            for i in range(int(2*const.R*const.M)+1):
                if ((bip[0]+i-off)<0)or((bip[0]+i-off)>const.M-1):
                    continue
                for j in range(int(2*const.R*const.M)+1):
                    if ((bip[1]+j-off)<0)or((bip[1]+j-off)>const.M-1):
                        continue                        
                    self.GeneralMatrix[bip[0]+i-off][bip[1]+j-off][0]= -1.0

        ## VISITED CELLS   
        for agent in self.agent_list:     
            agent.CountVisitedCells = 0
            agent.VisitedCells *= 0

        # RSSH: Assign target to all agents:
        self.assign_targets()


    def saveState(self): # AMM - Function to save variables from previous X steps // KEY B
        print("Saving: ",self.index_stored_state+1)

        self.stored_state = { # "Dictionary" with current game variables
            'score': self.score,
            'run': self.run,
            'zombie_spawn_rate': self.zombie_spawn_rate,
            'knight_player_num': self.knight_player_num,
            'archer_player_num': self.archer_player_num,
            'agent_selection': self.agent_selection,
            'agent_selector': self._agent_selector,
            'dead_agents': self.dead_agents,
            'agent_name_mapping': self.agent_name_mapping,
            'rewards': self.rewards,
            'cumulative_rewards': self._cumulative_rewards,
            'terminations': self.terminations,
            'truncations': self.truncations,
            'infos': self.infos,
            'frames': self.frames
        }

        self.stored_state['num_archers']=self.num_archers
        for i in range(self.num_archers):
            self.stored_state[f'dron2{i}_x']=self.archer_dict[f'dron2{i}'].rect.x
            self.stored_state[f'dron2{i}_y']=self.archer_dict[f'dron2{i}'].rect.y
            self.stored_state[f'dron2{i}_z']=self.archer_dict[f'dron2{i}'].z
            self.stored_state[f'dron2{i}_alive']=self.archer_dict[f'dron2{i}'].alive            
            self.stored_state[f'dron2{i}_angle']=self.archer_dict[f'dron2{i}'].angle            
            self.stored_state[f'dron2{i}_score']=self.archer_dict[f'dron2{i}'].score
            self.stored_state[f'dron2{i}_target']=self.archer_dict[f'dron2{i}'].target
            self.stored_state[f'dron2{i}_num_target']=self.archer_dict[f'dron2{i}'].num_target

        self.stored_state['num_knights']=self.num_knights
        for i in range(self.num_archers):
            self.stored_state[f'dron1{i}_x']=self.knight_dict[f'dron1{i}'].rect.x
            self.stored_state[f'dron1{i}_y']=self.knight_dict[f'dron1{i}'].rect.y
            self.stored_state[f'dron1{i}_z']=self.knight_dict[f'dron1{i}'].z
            self.stored_state[f'dron1{i}_alive']=self.knight_dict[f'dron1{i}'].alive            
            self.stored_state[f'dron1{i}_angle']=self.knight_dict[f'dron1{i}'].angle            
            self.stored_state[f'dron1{i}_score']=self.knight_dict[f'dron1{i}'].score
            self.stored_state[f'dron1{i}_target']=self.knight_dict[f'dron1{i}'].target
            self.stored_state[f'dron1{i}_num_target']=self.knight_dict[f'dron1{i}'].num_target

        self.stored_state['num_zombies_list']=len(self.zombie_list)
        for i in range(len(self.zombie_list)):
            self.stored_state[f'zombie{i}_x']=self.zombie_list.sprites()[i].rect.x
            self.stored_state[f'zombie{i}_y']=self.zombie_list.sprites()[i].rect.y
            self.stored_state[f'zombie{i}_z']=self.zombie_list.sprites()[i].z

        self.stored_state['num_zombies_list_seen']=len(self.zombie_list_seen)
        for i in range(len(self.zombie_list_seen)):     
            self.stored_state[f'zombie{i}_seen_x']=self.zombie_list_seen.sprites()[i].rect.x            
            self.stored_state[f'zombie{i}_seen_y']=self.zombie_list_seen.sprites()[i].rect.y
            self.stored_state[f'zombie{i}_seen_z']=self.zombie_list_seen.sprites()[i].z

        self.stored_state['num_bomb_list']=len(self.bomb_list)
        for i in range(len(self.bomb_list)):
            self.stored_state[f'bomb{i}_x']=self.bomb_list.sprites()[i].rect.x
            self.stored_state[f'bomb{i}_y']=self.bomb_list.sprites()[i].rect.y
            self.stored_state[f'bomb{i}_z']=self.bomb_list.sprites()[i].z

        # print(self.knight_dict[f'dron10'].rect.x)
        # print(self.agents)

        self.stored_states.append(self.stored_state)

    def restoreState(self): # Function to restore variables from previous X steps // S KEY
        print("Restoring: ",self.index_stored_state)

        self.agents = self.possible_agents
        self._agent_selector.reinit(self.agents)
        self.agent_selection = self._agent_selector.next()
       
        self._cumulative_rewards = {a: 0 for a in self.agents}
        self.terminations = dict(zip(self.agents, [False for _ in self.agents]))
        self.truncations = dict(zip(self.agents, [False for _ in self.agents]))
        self.infos = dict(zip(self.agents, [{} for _ in self.agents]))
        self.rewards = dict(zip(self.agents, [0 for _ in self.agents]))

        self.rewards = self.stored_states[self.index_stored_state]['rewards']
        self._cumulative_rewards = self.stored_states[self.index_stored_state]['cumulative_rewards']
        self.terminations = self.stored_states[self.index_stored_state]['terminations']
        self.truncations = self.stored_states[self.index_stored_state]['truncations']
        self.infos = self.stored_states[self.index_stored_state]['infos']

                # Dictionaries for holding new players and their weapons
        self.archer_dict = {}
        self.knight_dict = {}

        # Game Variables
        self.score = 0
        self.run = True
        self.zombie_spawn_rate = 0
        self.knight_player_num = self.archer_player_num = 0
        self.score = self.stored_states[self.index_stored_state]['score']
        self.run = self.stored_states[self.index_stored_state]['run']
        self.zombie_spawn_rate = self.stored_states[self.index_stored_state]['zombie_spawn_rate']
        self.knight_player_num = self.stored_states[self.index_stored_state]['knight_player_num']
        self.archer_player_num = self.stored_states[self.index_stored_state]['archer_player_num']

        # Creating Sprite Groups
        self.zombie_list = pygame.sprite.Group()
        self.zombie_list_seen = pygame.sprite.Group()
        self.archer_list = pygame.sprite.Group()
        self.knight_list = pygame.sprite.Group()

        # agent_list is a list of instances
        # agents is s list of strings
        self.agent_list = []
        self.agents = []
        self.dead_agents = []

        for i in range(self.num_archers):
            name = "dron2_" + str(i)
            self.archer_dict[f"dron2{self.archer_player_num}"] = Archer(
                agent_name=name
            )
            self.archer_dict[f"dron2{self.archer_player_num}"].rect.x = self.stored_states[self.index_stored_state][f'dron2{self.archer_player_num}_x']
            self.archer_dict[f"dron2{self.archer_player_num}"].rect.y = self.stored_states[self.index_stored_state][f'dron2{self.archer_player_num}_y']
            self.archer_dict[f"dron2{self.archer_player_num}"].z = self.stored_states[self.index_stored_state][f'dron2{self.archer_player_num}_z']
            self.archer_dict[f'dron2{self.archer_player_num}'].alive = self.stored_states[self.index_stored_state][f'dron2{self.archer_player_num}_alive']
            self.archer_dict[f'dron2{self.archer_player_num}'].angle = self.stored_states[self.index_stored_state][f'dron2{self.archer_player_num}_angle']
            self.archer_dict[f'dron2{self.archer_player_num}'].score = self.stored_states[self.index_stored_state][f'dron2{self.archer_player_num}_score']
            #self.archer_dict[f'dron2{self.archer_player_num}'].target = self.stored_states[self.index_stored_state][f'dron2{self.archer_player_num}_target']
            #self.archer_dict[f'dron2{self.archer_player_num}'].num_target = self.stored_states[self.index_stored_state][f'dron2{self.archer_player_num}_num_target']
            self.archer_dict[f'dron2{self.archer_player_num}'].direction = pygame.Vector2(0, -1).rotate(-self.archer_dict[f'dron2{self.archer_player_num}'].angle)
            self.archer_dict[f'dron2{self.archer_player_num}'].image = pygame.transform.rotate(self.archer_dict[f'dron2{self.archer_player_num}'].org_image, self.archer_dict[f'dron2{self.archer_player_num}'].angle)
            self.archer_dict[f'dron2{self.archer_player_num}'].rect = self.archer_dict[f'dron2{self.archer_player_num}'].image.get_rect(center=self.archer_dict[f'dron2{self.archer_player_num}'].rect.center)


            self.archer_list.add(self.archer_dict[f"dron2{self.archer_player_num}"])
            self.agent_list.append(self.archer_dict[f"dron2{self.archer_player_num}"])
            if i != self.num_archers - 1:
                self.archer_player_num += 1

        for i in range(self.num_knights):
            name = "dron1_" + str(i)
            self.knight_dict[f"dron1{self.knight_player_num}"] = Knight(
                agent_name=name
            )
            self.knight_dict[f"dron1{self.knight_player_num}"].rect.x = self.stored_states[self.index_stored_state][f'dron1{self.knight_player_num}_x']
            self.knight_dict[f"dron1{self.knight_player_num}"].rect.y = self.stored_states[self.index_stored_state][f'dron1{self.knight_player_num}_y']
            self.knight_dict[f"dron1{self.knight_player_num}"].z = self.stored_states[self.index_stored_state][f'dron1{self.knight_player_num}_z']
            self.knight_dict[f'dron1{self.knight_player_num}'].alive = self.stored_states[self.index_stored_state][f'dron1{self.knight_player_num}_alive']
            self.knight_dict[f'dron1{self.knight_player_num}'].angle = self.stored_states[self.index_stored_state][f'dron1{self.knight_player_num}_angle']
            self.knight_dict[f'dron1{self.knight_player_num}'].score = self.stored_states[self.index_stored_state][f'dron1{self.knight_player_num}_score']
            #self.knight_dict[f'dron1{self.knight_player_num}'].target = self.stored_states[self.index_stored_state][f'dron1{self.knight_player_num}_target']
            #self.knight_dict[f'dron1{self.knight_player_num}'].num_target = self.stored_states[self.index_stored_state][f'dron1{self.knight_player_num}_num_target']
            self.knight_dict[f'dron1{self.knight_player_num}'].direction = pygame.Vector2(0, -1).rotate(-self.knight_dict[f'dron1{self.knight_player_num}'].angle)
            self.knight_dict[f'dron1{self.knight_player_num}'].image = pygame.transform.rotate(self.knight_dict[f'dron1{self.knight_player_num}'].org_image, self.knight_dict[f'dron1{self.knight_player_num}'].angle)
            self.knight_dict[f'dron1{self.knight_player_num}'].rect = self.knight_dict[f'dron1{self.knight_player_num}'].image.get_rect(center=self.knight_dict[f'dron1{self.knight_player_num}'].rect.center)


            self.knight_list.add(self.knight_dict[f"dron1{self.knight_player_num}"])
            self.agent_list.append(self.knight_dict[f"dron1{self.knight_player_num}"])
            if i != self.num_knights - 1:
                self.knight_player_num += 1

        self.agent_name_mapping = {}
        a_count = 0
        for i in range(self.num_archers):
            a_name = "dron2_" + str(i)
            self.agents.append(a_name)
            self.agent_name_mapping[a_name] = a_count
            a_count += 1
        for i in range(self.num_knights):
            k_name = "dron1_" + str(i)
            self.agents.append(k_name)
            self.agent_name_mapping[k_name] = a_count
            a_count += 1


        # We remove the actual zombies
        for zombie in self.zombie_list:
            self.zombie_list.remove(zombie)
            del zombie

        num=self.stored_states[self.index_stored_state]['num_zombies_list']
        for i in range(num):
            zombie = Zombie(self.np_random)
            zombie.rect.x = self.stored_states[self.index_stored_state][f'zombie{i}_x']
            zombie.rect.y = self.stored_states[self.index_stored_state][f'zombie{i}_y']
            zombie.z = self.stored_states[self.index_stored_state][f'zombie{i}_z']
            zombie.image = get_image(os.path.join("img", "zombie2.png"))
            self.zombie_list.add(zombie)

        for zombie in self.zombie_list_seen:
            self.zombie_list_seen.remove(zombie)
            del zombie
        num=self.stored_states[self.index_stored_state]['num_zombies_list_seen']
        for i in range(num):
            zombie = Zombie(self.np_random)
            zombie.rect.x = self.stored_states[self.index_stored_state][f'zombie{i}_seen_x']
            zombie.rect.y = self.stored_states[self.index_stored_state][f'zombie{i}_seen_y']
            zombie.z = self.stored_states[self.index_stored_state][f'zombie{i}_seen_z']
            zombie.image = get_image(os.path.join("img", "zombie.png"))
            self.zombie_list_seen.add(zombie)

        # We remove the actual bombs
        for bomb in self.bomb_list:
            self.bomb_list.remove(bomb)
            del bomb
        num=self.stored_states[self.index_stored_state]['num_bomb_list']
        for i in range(num):
            bomb = Bomb(self.np_random)
            bomb.rect.x = self.stored_states[self.index_stored_state][f'bomb{i}_x']
            bomb.rect.y = self.stored_states[self.index_stored_state][f'bomb{i}_y']
            bomb.z = self.stored_states[self.index_stored_state][f'bomb{i}_z']
            bomb.image = get_image(os.path.join("img", "bomb.png"))
            self.bomb_list.add(bomb)

        self.assign_targets()
        self.frames = 0
        self.frames = self.stored_states[self.index_stored_state][f'frames']

        if self.render_mode is not None:
            self.render()
        else:
            self.screen = pygame.Surface((const.SCREEN_WIDTH, const.SCREEN_HEIGHT))

        # RSSH: Assign target to all agents:

    def reset(self, seed=None, options=None):
        if(options == 1): # SAVE STATE // S KEY            
            self.saveState()
            self.index_stored_state=self.num_stored_state  
            self.num_stored_state+=1                
            print(self.index_stored_state)
           
        elif(options==2): # GO BACK (RESTORE) // B KEY            
            if (self.index_stored_state>=0):
                self.restoreState()
                self.index_stored_state-=1
            else:
                print("Not stored previous states")            
            print(self.index_stored_state)

        elif(options==3): # GO FORWARD (RESTORE) // F KEY                       
            if (self.index_stored_state<self.num_stored_state-1):
                self.index_stored_state+=1
                self.restoreState()
            else:
                print("Not more stored states")
            print(self.index_stored_state)                
        elif(options==4): # INFO         
                
            self.info_instance.info_ini()
            
            i=0    
            for agent in self.agent_list:
                obs = self.observe(agent.agent_name)

                obs_scaled_01 = (obs + 1) / 2.0 # Change the range of obs from -1 a 1 to 0-1
                obs_gray = np.mean(obs_scaled_01, axis=-1) # Change to gray scale
                obs_rgb = np.array(lime_image.gray2rgb(obs_gray) * 255, dtype=np.uint8) # Change from  0-1 to 0-255

                if (i==1):
                    self.info_instance.x_new_left.set(str(agent.rect.x))
                    self.info_instance.y_new_left.set(str(agent.rect.y))
                    self.info_instance.z_new_left.set(str(agent.z))
                    self.info_instance.obs_left=obs_rgb                    
                else:                    
                    self.info_instance.x_new_right.set(str(agent.rect.x))
                    self.info_instance.y_new_right.set(str(agent.rect.y))
                    self.info_instance.z_new_right.set(str(agent.z))                    
                    self.info_instance.obs_right=obs_rgb
                i+=1

            self.info_instance.info()
            i=0            
            for agent in self.agent_list:
                if (i==1):
                    agent.rect.x = float(self.info_instance.x_new_left.get())
                    agent.rect.y = float(self.info_instance.y_new_left.get())
                    agent.z = float(self.info_instance.z_new_left.get())
                else:                    
                    agent.rect.x = float(self.info_instance.x_new_right.get())
                    agent.rect.y = float(self.info_instance.y_new_right.get())
                    agent.z = float(self.info_instance.z_new_right.get())
                i+=1

            if self.render_mode == "human":
                self.render()           
            print("SALGO")

        elif(options==5): # INFO                       
            self.MoveAgentTarget()

        else: # RESET ORIGINAL
            if seed is not None:
                self._seed(seed=seed)
            self.agents = self.possible_agents
            self._agent_selector.reinit(self.agents)
            self.agent_selection = self._agent_selector.next()
            self.rewards = dict(zip(self.agents, [0 for _ in self.agents]))
            self._cumulative_rewards = {a: 0 for a in self.agents}
            self.terminations = dict(zip(self.agents, [False for _ in self.agents]))
            self.truncations = dict(zip(self.agents, [False for _ in self.agents]))
            self.infos = dict(zip(self.agents, [{} for _ in self.agents]))
            self.reinit()

            while True:
                self.step(0)
                if (
                    self.terminations[self.agent_selection]
                    or self.truncations[self.agent_selection]
                ):
                    print("Fin reinit() termination or truncation")
                    print(len(self.zombie_list_seen))
                    #self.reset(seed=seed)
                    break



                gv.num_cycles_reinit+=1
                #print(gv.num_cycles_reinit)
                if len(self.zombie_list_seen)>0:  # Any agent has detect an enemy
                    # ONLY FOR TRAINING
                    # for agent in self.agent_list:
                    #     if (agent.searching_state==0):
                    #         agent.searching_state = 1 
                    #         agent.steps_from_enemy = 0
                    #         np.copyto(agent.first_target, self.zombie_list_seen.sprites()[0].vector_state) 
                    #         #print(agent.first_target)

                    print("Fin reinit()")
                    break

    # Function to move the agents target by clicking the left mouse button
    def MoveAgentTarget(self):
        moving = False
        running = True
        agent_move = self.archer_dict[f"dron2{0}"]
        print('Entering cursor control mode')
        while running:
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == pygame.BUTTON_LEFT:
                        for i in range(self.num_archers):                            
                            if self.archer_dict[f"dron2{i}"].rect.collidepoint(event.pos):
                                agent_move = self.archer_dict[f"dron2{i}"]
                                moving = True                                
                        for i in range(self.num_knights):                            
                            if self.knight_dict[f"dron1{i}"].rect.collidepoint(event.pos):
                                agent_move = self.knight_dict[f"dron1{i}"]
                                moving = True
                    if event.button == pygame.BUTTON_RIGHT:     
                        agent_move.target[0] = event.pos[0] / const.SCREEN_WIDTH
                        agent_move.target[1] = event.pos[1] / const.SCREEN_HEIGHT
                        agent_move.correction=1
                        
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_m:
                        print('Leaving cursor control mode')
                        running = False      
                elif event.type == pygame.MOUSEBUTTONUP:
                    moving = False
                    self.assign_targets()                    
                elif event.type == pygame.MOUSEMOTION and moving:
                    agent_move.rect.move_ip(event.rel)              

            pygame.draw.rect(self.screen, (200, 200, 200), agent_move.rect, 2)
            pygame.display.update()
            if self.render_mode == "human":
                self.render()


    def DistQ(self, target_coord, agent_coord, state):
        target_coord = target_coord * const.M
        agent_coord = agent_coord * const.M
        x_agent=int(agent_coord[0])
        y_agent=int(agent_coord[1])   
        z_agent=int(agent_coord[2])   
        x_tar=int(target_coord[0])
        y_tar=int(target_coord[1])  
        z_tar=int(target_coord[2])  
   
        if (state[x_agent][y_agent][0]==-1):
            return 2.0
        
        dist1=0
        dist2=0
        dist3=0
        dist1 += abs(target_coord[0]-agent_coord[0])
        dist2 += abs(target_coord[1]-agent_coord[1])
        dist2 += abs(target_coord[2]-agent_coord[2])
 
        return (dist1+dist2+dist3)/const.M
     
    def DistQ_zombies(self, target_coord, agent_coord, state):
        agent_coord = agent_coord * const.M
        x_agent=int(agent_coord[0])
        y_agent=int(agent_coord[1])   
  
        if (state[x_agent][y_agent][0]==-1):
            return 2.0

        len_z_l_s = len(self.zombie_list_seen)

        dist_total=0

        if len_z_l_s > 0: #if there is a zombie seen
        #if agent.searching_state > 0: #if there is a zombie seen            
            bip_z = []
            bip_z = [0, 0, 0]  
            # for the zombie un the list:
            for zombie in self.zombie_list_seen:                    
                zombie_pos_x = zombie.rect.x / const.SCREEN_WIDTH #assign the x component to the x position
                zombie_pos_y = zombie.rect.y / const.SCREEN_HEIGHT #assign the y component to the y position
                zombie_pos_z = zombie.z / const.SCREEN_Z #assign the y component to the y position

                zombie_pos_x = zombie_pos_x * const.M #adjustments
                zombie_pos_y = zombie_pos_y * const.M
                zombie_pos_z = zombie_pos_z * const.M
                bip_z[0] = int(zombie_pos_x) #create bip_z component x and y
                bip_z[1] = int(zombie_pos_y)
                bip_z[2] = int(zombie_pos_z)

                difference = agent_coord-bip_z
                dist = (abs(difference[0])+abs(difference[1])+abs(difference[2])) / const.M 
                dist_total += dist / len_z_l_s
        else:
            return 2.0

        return dist_total
    

################################################################################################
################################################################################################
## NO USED FUNCTIONS

    def DistQ2(self, target_coord, agent_coord,state): #new
        #print(target_coord)
        target_coord = target_coord * const.M
        agent_coord = agent_coord * const.M
        x_agent=int(agent_coord[0])
        y_agent=int(agent_coord[1])      
        x_tar=int(target_coord[0])
        y_tar=int(target_coord[1])  

        if (state[x_tar][y_tar][0]==-1):
            return 2.0
            # SEARCHING ENEMIES
            #return 0

        dist1=0
        dist2=0
        dist1 += abs(target_coord[0]-agent_coord[0])
        dist2 += abs(target_coord[1]-agent_coord[1]) 

        return (dist1+dist2)/const.M

    def Shadow(self, target_coord, agent_coord, state): #new
        target_coord = target_coord * const.M
        agent_coord = agent_coord * const.M
        x_agent=int(agent_coord[0])
        y_agent=int(agent_coord[1])   
        x_tar=int(target_coord[0])
        y_tar=int(target_coord[1])  
   
        if (state[x_agent][y_agent][0]==-1):
            return 2.0
        
        dist1=0
        dist2=0
        dist1 += abs(x_tar-x_agent)
        dist2 += abs(y_tar-y_agent)

        sub_state = state[np.min([x_tar,x_agent]):np.max([x_tar,x_agent])+1,np.min([y_tar,y_agent]):np.max([y_tar,y_agent])+1]
        num=-1.0*float(np.min(np.sum(sub_state,axis=0)))
        if (abs(dist1)+1 == int(num)):
            return 1
        num=-1.0*float(np.min(np.sum(sub_state,axis=1)))
        if (abs(dist2) +1 == int(num)):            
            return 1
        return 0

    def ComputeAngle(self, x, y):
        # X, Y relative coordinates respect the agent
        # RSSH to avoid dividion by zero
        x += 0.000001
        angle_agent = math.degrees(math.atan(y/x))
        if (y>0)and(x>0):
            angle_agent=90-angle_agent
        if (y>0)and(x<0):
            angle_agent=angle_agent
        if (y<0)and(x>0):
            angle_agent=90-angle_agent
        if (y<0)and(x<0):
            angle_agent=-90-angle_agent

        return angle_agent


    def fill_matrixes3d(self,bomb_list):
        # Borders
        for i in range(const.M):
            for j in range(const.M):
                #for k in range(const.M):
                    #if (i<=int(const.MARGIN*50))or(i>=int((1-const.MARGIN)*50))or(j<=int(const.MARGIN*50))or(j>=int((1-const.MARGIN)*50))or(k<=int(const.MARGIN*50))or(k>=int((1-const.MARGIN)*50)):
                    if (i<=int(const.MARGIN*const.M))or(i>=int((1-const.MARGIN)*const.M))or(j<=int(const.MARGIN*const.M))or(j>=int((1-const.MARGIN)*const.M)):
                        for n in range(self.max_zombies):
                            self.matrixes3d[n][i][j]=250
        # Bombs
        for bomb in self.bomb_list:
            bomb_pos = bomb.vector_state
            bomb_pos = bomb_pos[0:2]
            bomb_pos = bomb_pos * const.M
            bip = bomb_pos.astype(int)            
            off = int(const.R*const.M)            
            for i in range(int(2*const.R*const.M)+1):
                if ((bip[0]+i-off)<0)or((bip[0]+i-off)>const.M-1):
                    continue
                for j in range(int(2*const.R*const.M)+1):
                    if ((bip[1]+j-off)<0)or((bip[1]+j-off)>const.M-1):
                        continue                        
                    # for k in range(int(2*const.R*const.M)+1):
                    #     if ((bip[2]+k-off)<0)or((bip[2]+k-off)>const.M-1):
                    #         continue   
                    point = [bip[0]+i-off, bip[1]+j-off] 
                    dist = np.linalg.norm(point-bip, axis=0, keepdims=True)
                    if (dist<=const.R*const.M):
                        for n in range(self.max_zombies):
                            self.matrixes3d[n][bip[0]+i-off][bip[1]+j-off]=250


    def fill_adjacent_distance(self, tic, n):
        matrix3d = self.matrixes3d[n]
        #if (matrix3d[tic[0]][tic[1]]==200):
        #    return
        
        self.num_num+=1

        if (tic[0]>1):
            if (matrix3d[tic[0]-1][tic[1]] < 250)and(matrix3d[tic[0]][tic[1]] + 1 < matrix3d[tic[0]-1][tic[1]]):
                matrix3d[tic[0]-1][tic[1]]  = matrix3d[tic[0]][tic[1]] + 1
                tic_next = [tic[0]-1,tic[1]] 
            #print(tic_next)
            #print(matrix3d[tic[0]-1][tic[1]])           
                self.fill_adjacent_distance(tic_next,n)
        if (tic[0]<const.M-1):
            if (matrix3d[tic[0]+1][tic[1]] < 250)and(matrix3d[tic[0]][tic[1]]  + 1 < matrix3d[tic[0]+1][tic[1]]):
                matrix3d[tic[0]+1][tic[1]]  = matrix3d[tic[0]][tic[1]]  + 1
                tic_next = [tic[0]+1,tic[1]]            
                self.fill_adjacent_distance(tic_next,n)
        if (tic[1]>1):
            if (matrix3d[tic[0]][tic[1]-1] < 250)and(matrix3d[tic[0]][tic[1]] + 1 < matrix3d[tic[0]][tic[1]-1]):          
                matrix3d[tic[0]][tic[1]-1] = matrix3d[tic[0]][tic[1]] + 1
                tic_next = [tic[0],tic[1]-1]
                self.fill_adjacent_distance(tic_next,n)
        if (tic[1]<const.M-1):
            if (matrix3d[tic[0]][tic[1]+1] < 250)and(matrix3d[tic[0]][tic[1]] + 1 < matrix3d[tic[0]][tic[1]+1]):
                matrix3d[tic[0]][tic[1]+1] = matrix3d[tic[0]][tic[1]] + 1
                tic_next = [tic[0],tic[1]+1]  
                self.fill_adjacent_distance(tic_next,n)                             

 
    # Fill with -1 and with 10000 close to the obstacles.
    def dijkstra_distance(self, n, target_coord):
        matrix3d = self.matrixes3d[n]
        target_coord = target_coord * const.M
        tic = target_coord.astype(int)
        matrix3d[tic[0]][tic[1]]=0

        self.num_num=0
        self.fill_adjacent_distance(tic, n)

# RSSH: To test and additional strategy of reward
    def ExpertReward(self, agent):

        obs = self.observe(agent)
        #print("-----")
        #print(obs)
        #print("-----")

        # RSSH to avoid dividion by zero
        obs[0][5] += 0.000001
        obs[4][2] += 0.000001

        angle_agent = math.degrees(math.atan(-obs[0][4]/-obs[0][5]))
        if (-obs[0][4]/-obs[0][5]>0)and(-obs[0][4]<0)and(angle_agent>0):
            angle_agent=angle_agent+180
        if (-obs[0][4]/-obs[0][5]<0)and(-obs[0][4]>0)and(angle_agent<0):
            angle_agent=angle_agent+180                

        angle_target = math.degrees(math.atan(-obs[4][1]/-obs[4][2]))
        if (-obs[4][1]/-obs[4][2]>0)and(-obs[4][1]<0)and(angle_target>0):
            angle_target=angle_target+180
        if (-obs[4][1]/-obs[4][2]<0)and(-obs[4][1]>0)and(angle_target<0):
            angle_target=angle_target+180                

        angle_difference = angle_target - angle_agent
        if (angle_difference>=360):
            angle_difference-=360

        if (abs(angle_difference)<const.PLAYER_ANG_RATE): # FORWARD
            action=0
        elif (abs(180-abs(angle_difference))<const.PLAYER_ANG_RATE): # BACKWARD
            action=1
        elif (angle_difference>0):  #CCW
            action=2
        elif (angle_difference<0): #CW
            action=3
        elif (abs(obs[4][3]<0.1)) and (obs[4][3]>0): #UP
            action=4
        elif (abs(obs[4][3]<0.1)) and (obs[4][3]<0): #DOWN
            action=5            
        #print(obs)
        #print(angle_agent)
        #print(angle_target)
        #print(angle_difference)
        #print(action)
        return action

    # RSSH: distance from one point to a line
    def lineseg_dist(self, p, a, b):
        # normalized tangent vector
        d = np.divide(b - a, np.linalg.norm(b - a))
        # signed parallel distance components
        s = np.dot(a - p, d)
        t = np.dot(p - b, d)
        # clamped parallel distance
        h = np.maximum.reduce([s, t, 0])
        # perpendicular distance component
        c = np.cross(p - a, d)
        return np.hypot(h, np.linalg.norm(c))
    
    # RSSH: To test and additional strategy of reward
    def DirectView(self, agent, rad):
        obs = self.observe(agent)
        offset = 1 + self.num_tracked - self.max_zombies + 1 - self.max_bombs
        dist2target=obs[offset-1][0]
        TargePosition=obs[offset-1][1:4]
        for i in range(self.max_bombs):
            dist2bomb=obs[i+offset][0]            
            BombPosition=obs[i+offset][1:4]
            distbombtotarget=np.linalg.norm((BombPosition-TargePosition), axis=0, keepdims=True) / np.sqrt(3)        
            distbombtoline = self.lineseg_dist(BombPosition, np.zeros(3), TargePosition)
            if ((dist2bomb<dist2target)and(distbombtotarget<dist2target)and(distbombtoline<rad)):
                return False
        
        return True
        

    # Spawn Zombies at Random Location at every 100 iterations
    def spawn_zombie(self):
        if len(self.zombie_list) < self.max_zombies:
            self.zombie_spawn_rate += 1
            zombie = Zombie(self.np_random)

            if self.zombie_spawn_rate >= self.spawn_rate:
                zombie.rect.x = self.np_random.integers(0, const.SCREEN_WIDTH)
                # RSSH
                #zombie.rect.y = 5
                zombie.rect.y = self.np_random.integers(0, const.SCREEN_HEIGHT/2)
                zombie.y = self.np_random.integers(0, const.SCREEN_Z)
                self.zombie_list.add(zombie)
                self.zombie_spawn_rate = 0

# The original code for this game, that was added by J K Terry, was
# created by Dipam Patel in a different repository (hence the git history)

# Game art purchased from https://finalbossblues.itch.io/time-fantasy-monsters
# and https://finalbossblues.itch.io/icons
        

