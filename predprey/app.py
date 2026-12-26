"""Interactive window loop."""
import pygame

from .controller import tick
from .renderer import draw_world


def handle_key(key, world, paused):
    if key == pygame.K_r:
        world.reset()
    if key == pygame.K_SPACE:
        return not paused
    return paused


def handle_events(world, paused):
    """Returns (running, paused)."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False, paused
        if event.type == pygame.KEYDOWN:
            paused = handle_key(event.key, world, paused)
    return True, paused


def update(world):
    if world.is_done():
        world.reset()
    else:
        tick(world)


def run_window(world):
    pygame.init()
    screen = pygame.display.set_mode((world.config.width, world.config.height))
    pygame.display.set_caption("Wolves and Rabbits")
    font, clock = pygame.font.Font(None, 24), pygame.time.Clock()
    running, paused = True, False
    while running:
        running, paused = handle_events(world, paused)
        if not paused:
            update(world)
        draw_world(screen, font, world)
        clock.tick(world.config.fps)
    pygame.quit()
