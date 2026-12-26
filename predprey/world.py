"""Simulation state. Has no knowledge of drawing or of how actions are chosen."""
import random

from .agents import RABBIT, WOLF, spawn
from .eating import resolve_eating
from .observations import observe
from .physics import move


class World:
    def __init__(self, config, seed=None):
        self.config = config
        self.rng = random.Random(seed)
        self.reset()

    def reset(self):
        self.steps = 0
        self.agents = self._spawn_all()

    def _spawn_all(self):
        species = ([(WOLF, self.config.wolf)] * self.config.wolf.count
                   + [(RABBIT, self.config.rabbit)] * self.config.rabbit.count)
        return [spawn(i, name, traits, self.config, self.rng)
                for i, (name, traits) in enumerate(species)]

    def living(self, species=None):
        return [a for a in self.agents
                if a.alive and species in (None, a.species)]

    def observations(self):
        bounds = (self.config.width, self.config.height)
        alive = self.living()
        return {a.id: observe(a, alive, bounds) for a in alive}

    def step(self, actions):
        """Apply {agent_id: desired_heading}. Returns this step's catches."""
        for agent in self.living():
            move(agent, actions.get(agent.id, agent.heading),
                 self.config.width, self.config.height)
        self.steps += 1
        return resolve_eating(self.living(WOLF), self.living(RABBIT))

    def is_done(self):
        return not self.living(RABBIT) or self.steps >= self.config.max_steps
