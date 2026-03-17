import pygame


def draw_points(screen, points):
    for p in points:
        pygame.draw.circle(screen, (255, 0, 0), p, 5)

def draw_control(screen, points):
    for i in range(len(points) - 1):
        pygame.draw.aaline(screen, (0, 0, 255), points[i], points[i + 1])

def draw_curve(screen, curve_points):
    for i in range(len(curve_points) - 1):
        pygame.draw.line(screen, (255, 255, 0), curve_points[i], curve_points[i + 1], 3)

def draw_levels(screen, levels, colors):
    for i, level in enumerate(levels):
        color = colors[i % len(colors)]
        for j in range(len(level) - 1):
            pygame.draw.aaline(screen, color, level[j], level[j + 1])