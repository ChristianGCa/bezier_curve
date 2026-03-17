import math

def bezier_point(points, t):
    n = len(points) - 1
    x = 0
    y = 0

    for i, p in enumerate(points):
        binomial = math.comb(n, i)

        coef = binomial * ((1 - t) ** (n - i)) * (t ** i)

        x += coef * p[0]
        y += coef * p[1]

    return (x, y)

def de_casteljau_steps(points, t):
    levels = [points]
    current = points
    while len(current) > 1:
        next_level = []
        for i in range(len(current) - 1):
            x = (1 - t) * current[i][0] + t * current[i + 1][0]
            y = (1 - t) * current[i][1] + t * current[i + 1][1]
            next_level.append((x, y))
        levels.append(next_level)
        current = next_level
    return levels