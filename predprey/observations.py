"""What an agent can see. Stage 2 will turn this into network input."""
from dataclasses import dataclass

from .geometry import distance


@dataclass
class Observation:
    me: object
    allies: list   # visible same-species agents, nearest first
    enemies: list  # visible other-species agents, nearest first
    bounds: tuple  # (width, height)


def can_see(viewer, other):
    return (other.alive and other.id != viewer.id
            and distance(viewer.position, other.position) <= viewer.traits.vision)


def visible_agents(viewer, agents):
    seen = [a for a in agents if can_see(viewer, a)]
    return sorted(seen, key=lambda a: distance(viewer.position, a.position))


def observe(viewer, agents, bounds):
    seen = visible_agents(viewer, agents)
    allies = [a for a in seen if a.species == viewer.species]
    enemies = [a for a in seen if a.species != viewer.species]
    return Observation(viewer, allies, enemies, bounds)
