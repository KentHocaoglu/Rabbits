"""Movement rules."""
import math

from .geometry import clamp, turn_toward


def steer(agent, desired_heading):
    agent.heading = turn_toward(
        agent.heading, desired_heading, agent.traits.turn_rate)


def advance(agent, width, height):
    """Move forward one step, staying inside the walls."""
    x, y = agent.position
    radius = agent.traits.radius
    x += math.cos(agent.heading) * agent.traits.speed
    y += math.sin(agent.heading) * agent.traits.speed
    agent.position = (clamp(x, radius, width - radius),
                      clamp(y, radius, height - radius))


def move(agent, desired_heading, width, height):
    steer(agent, desired_heading)
    advance(agent, width, height)
