"""Pygame drawing: wolves are red triangles, rabbits are blue circles."""
import math

import pygame

from .agents import RABBIT, WOLF

BACKGROUND = (245, 245, 240)
RED = (200, 40, 40)
BLUE = (40, 90, 200)
TEXT = (30, 30, 30)


def triangle_points(agent):
    """Nose points along the heading."""
    x, y = agent.position
    size = agent.traits.radius * 1.4
    return [(x + math.cos(agent.heading + offset) * size,
             y + math.sin(agent.heading + offset) * size)
            for offset in (0, 2.5, -2.5)]


def draw_wolf(screen, wolf):
    pygame.draw.polygon(screen, RED, triangle_points(wolf))


def draw_rabbit(screen, rabbit):
    pygame.draw.circle(screen, BLUE, rabbit.position, rabbit.traits.radius)


def draw_stats(screen, font, world):
    label = (f"Wolves: {len(world.living(WOLF))}   "
             f"Rabbits: {len(world.living(RABBIT))}   Step: {world.steps}   "
             "[Space] pause  [R] reset")
    screen.blit(font.render(label, True, TEXT), (10, 10))


def draw_world(screen, font, world):
    screen.fill(BACKGROUND)
    for rabbit in world.living(RABBIT):
        draw_rabbit(screen, rabbit)
    for wolf in world.living(WOLF):
        draw_wolf(screen, wolf)
    draw_stats(screen, font, world)
    pygame.display.flip()
