import math


def solve(a, b, c):
    discriminant = b * b - 4 * a * c

    racine1 = (-b - math.sqrt(discriminant)) / (2 * a)
    racine2 = (-b + math.sqrt(discriminant)) / (2 * a)

    return (racine1, racine2)