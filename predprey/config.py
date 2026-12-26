"""All tunable numbers live here."""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class SpeciesConfig:
    count: int
    speed: float       # pixels per step
    turn_rate: float   # max radians per step
    vision: float      # pixels
    radius: float      # pixels


@dataclass(frozen=True)
class Config:
    width: int = 900
    height: int = 700
    max_steps: int = 2000
    fps: int = 60
    wolf: SpeciesConfig = field(
        default_factory=lambda: SpeciesConfig(5, 2.6, 0.12, 220, 10))
    rabbit: SpeciesConfig = field(
        default_factory=lambda: SpeciesConfig(30, 2.9, 0.30, 130, 6))
