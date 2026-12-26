"""Scripted behaviour. A policy maps an Observation to a desired heading."""
import math

from .geometry import angle_of, subtract

WALL_MARGIN = 60


def wander(observation, rng):
    return observation.me.heading + rng.uniform(-0.3, 0.3)


def chase_policy(observation, rng):
    if not observation.enemies:
        return wander(observation, rng)
    target = observation.enemies[0]
    return angle_of(subtract(target.position, observation.me.position))


def threat_push(me, threat):
    """Vector away from a threat, stronger when it is closer."""
    dx, dy = subtract(me.position, threat.position)
    squared = max(dx * dx + dy * dy, 1.0)
    return (dx / squared, dy / squared)


def wall_push_1d(value, size):
    """Push back toward the middle when within WALL_MARGIN of an edge."""
    low = max(0.0, WALL_MARGIN - value)
    high = max(0.0, WALL_MARGIN - (size - value))
    return (low - high) / WALL_MARGIN * 0.03


def flee_vector(observation):
    me = observation.me
    pushes = [threat_push(me, wolf) for wolf in observation.enemies]
    pushes.append(tuple(wall_push_1d(v, s)
                        for v, s in zip(me.position, observation.bounds)))
    return (sum(p[0] for p in pushes), sum(p[1] for p in pushes))


def flee_policy(observation, rng):
    vector = flee_vector(observation)
    if math.hypot(*vector) == 0:
        return wander(observation, rng)
    return angle_of(vector)
