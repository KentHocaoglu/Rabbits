"""Connects policies to the world. Swap in learned policies here later."""
from .agents import RABBIT, WOLF
from .policies import chase_policy, flee_policy

SCRIPTED = {WOLF: chase_policy, RABBIT: flee_policy}


def choose_actions(world, policies):
    return {agent_id: policies[obs.me.species](obs, world.rng)
            for agent_id, obs in world.observations().items()}


def tick(world, policies=SCRIPTED):
    return world.step(choose_actions(world, policies))
