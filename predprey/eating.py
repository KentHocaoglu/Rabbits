"""Catching and eating rabbits."""
from .geometry import distance


def is_touching(a, b):
    return distance(a.position, b.position) <= a.traits.radius + b.traits.radius


def find_catch(wolf, rabbits):
    return next((r for r in rabbits if r.alive and is_touching(wolf, r)), None)


def eat(wolf, rabbit):
    rabbit.alive = False
    wolf.meals += 1


def resolve_eating(wolves, rabbits):
    """Each wolf eats at most one rabbit per step. Returns (wolf, rabbit) pairs."""
    catches = []
    for wolf in wolves:
        rabbit = find_catch(wolf, rabbits)
        if rabbit is not None:
            eat(wolf, rabbit)
            catches.append((wolf, rabbit))
    return catches
