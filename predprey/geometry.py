"""Small 2D vector and angle helpers. Vectors are (x, y) tuples."""
import math


def subtract(a, b):
    return (a[0] - b[0], a[1] - b[1])


def distance(a, b):
    return math.dist(a, b)


def angle_of(vector):
    return math.atan2(vector[1], vector[0])


def wrap_angle(angle):
    """Map an angle into [-pi, pi)."""
    return (angle + math.pi) % (2 * math.pi) - math.pi


def turn_toward(current, target, max_turn):
    difference = wrap_angle(target - current)
    step = max(-max_turn, min(max_turn, difference))
    return wrap_angle(current + step)


def clamp(value, low, high):
    return max(low, min(high, value))
