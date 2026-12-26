"""Agent state and creation."""
import math
from dataclasses import dataclass

from .config import SpeciesConfig

WOLF = "wolf"
RABBIT = "rabbit"


@dataclass
class Agent:
    id: int
    species: str
    traits: SpeciesConfig
    position: tuple
    heading: float
    alive: bool = True
    meals: int = 0


def random_position(rng, width, height, margin):
    return (rng.uniform(margin, width - margin),
            rng.uniform(margin, height - margin))


def random_heading(rng):
    return rng.uniform(-math.pi, math.pi)


def spawn(agent_id, species, traits, config, rng):
    position = random_position(rng, config.width, config.height, traits.radius)
    return Agent(agent_id, species, traits, position, random_heading(rng))
