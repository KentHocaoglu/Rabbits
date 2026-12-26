"""Usage: python main.py [--headless] [--seed N]"""
import argparse

from predprey.agents import RABBIT
from predprey.config import Config
from predprey.controller import tick
from predprey.world import World


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--headless", action="store_true")
    parser.add_argument("--seed", type=int)
    return parser.parse_args()


def run_headless(world):
    while not world.is_done():
        tick(world)
    eaten = world.config.rabbit.count - len(world.living(RABBIT))
    print(f"steps={world.steps} rabbits_eaten={eaten}")


def main():
    args = parse_args()
    world = World(Config(), args.seed)
    if args.headless:
        run_headless(world)
    else:
        from predprey.app import run_window  # pygame only needed here
        run_window(world)


if __name__ == "__main__":
    main()
