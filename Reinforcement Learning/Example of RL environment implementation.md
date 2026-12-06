Tags:
- #coding 
- #reinforcement-learning 

```Python

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Patch

class Warehouse():

    """
    Main implementaiton of environment class. 
    
    Now, in OOP usually each behavior of the system you want to reproduce needs to be assigned to each of its components.
    In RL, usually it is better to have the agent which only has a value function, reward system and policy. The environment will be 
    an external component which will return to the agent both the reward and its future state, plus a boolean that tells when
    the agent has arrived or not.
    
    That is the standard convention: an RL agent should always know only the space of the actions (continuous, discrete),
    the current policy and the value function at each possible state (or action-state pair). 
    
    The environment role is to provide three specific information: translating an action from index chosen in the state, to update the state
    by implementing the current logic of the environment, and to provide the agent the relevant information of the new state, as well as the reward. 
    
    In general, the environment owns the dynamics, the rewards and the termination rule.
    """
    def __init__(
            self, 
            height : int, 
            width: int,
            start: tuple,
            goal: tuple,
            pickup : tuple,
            walls : list[tuple],
            recharge_position : list[tuple], 
            ):

        # arena
        self.height= height
        self.width = width
        
        # scenario
        self.start = start
        self.goal = goal
        self.pickup = pickup # pickup cell
        self.walls = walls
        self.recharge_position = recharge_position
        
          # the agent chooses an index in range(n_actions); the env translates it
        self.max_battery = 10
        self.actions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # up, right, down, left
        self.n_actions = len(self.actions)

        self.reset()

    def _get_state(self) -> tuple:
        """Flat, hashable state: (x, y, has_package, battery)."""
        return (*self.position, self.has_package, self.battery)

    def reset(self) -> tuple:
        self.position = self.start
        self.has_package = False
        self.battery = self.max_battery
        return self._get_state()

    def step(self, action: int):
        """
        Apply the action (an index into self.actions).
        Returns (next_state, reward, done).
        """
        dx, dy = self.actions[action]
        new_position = (self.position[0] + dx, self.position[1] + dy)

        # movement: walls and borders only block the move
        if not (self._out_of_boundaries(new_position) or new_position in self.walls):
            self.position = new_position

        # every action costs one unit of battery, even if the robot stays put
        self.battery -= 1

        # pickup
        if self.position == self.pickup:
            self.has_package = True

        # outcome: order matters (good events win over running out of battery)
        if self.position == self.goal and self.has_package:
            reward, done = 20, True
        elif self.position in self.recharge_position:
            self.battery = self.max_battery
            reward, done = -1, False
        elif self.battery == 0:
            reward, done = -20, True
        else:
            reward, done = -1, False

        # single return
        return self._get_state(), reward, done

    def _out_of_boundaries(self, position: tuple) -> bool:
        x, y = position
        return not (0 <= x < self.width and 0 <= y < self.height)

    def render(self, agent: tuple = None):
        fig, ax = plt.subplots(figsize=(6, 6))

        special = {w: ("dimgray", "") for w in self.walls}
        special.update({r: ("gold", "R") for r in self.recharge_position})
        special[self.start] = ("tab:blue", "S")
        special[self.pickup] = ("tab:orange", "P")
        special[self.goal] = ("tab:green", "G")

        for x in range(self.width):
            for y in range(self.height):
                color, label = special.get((x, y), ("white", ""))
                ax.add_patch(Rectangle((x, y), 1, 1, facecolor=color, edgecolor="black"))
                ax.text(x + 0.5, y + 0.5, label, ha="center", va="center",
                        fontsize=18, fontweight="bold")

        if agent is not None:
            ax.plot(agent[0] + 0.5, agent[1] + 0.5, "o", color="red", markersize=18)

        ax.set_xlim(0, self.width)
        ax.set_ylim(0, self.height)
        ax.set_aspect("equal")
        ax.set_xticks([x + 0.5 for x in range(self.width)], labels=range(self.width))
        ax.set_yticks([y + 0.5 for y in range(self.height)], labels=range(self.height))
        ax.tick_params(length=0)

        legend = [Patch(facecolor=c, edgecolor="black", label=l) for c, l in [
            ("tab:blue", "Start"), ("tab:orange", "Pickup"), ("tab:green", "Goal"),
            ("gold", "Ricarica"), ("dimgray", "Muro")]]
        ax.legend(handles=legend, loc="upper left", bbox_to_anchor=(1.02, 1))

        plt.tight_layout()
        plt.show()

```