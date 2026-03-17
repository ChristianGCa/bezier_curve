import pygame
from bezier_point import bezier_point, de_casteljau_steps
from draw import draw_points, draw_control, draw_curve, draw_levels

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Curva de Bézier")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 24)

points = []
animating = False
t_current = 0.0
curve_points = []
colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (255, 0, 255), (0, 255, 255)]

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            points.append(pos)
            print("Pontos: ", points)
            animating = True
            t_current = 0.0
            curve_points = []

    screen.fill((0, 0, 0))

    draw_points(screen, points)

    if len(points) == 2:
        pygame.draw.aaline(screen, (255, 255, 255), points[0], points[1])

    if len(points) >= 3:
        if animating:
            levels = de_casteljau_steps(points, t_current)
            draw_levels(screen, levels, colors)

            final_point = levels[-1][0]
            curve_points.append(final_point)

            draw_curve(screen, curve_points)
            t_current += 0.005
            if t_current >= 1.0:
                animating = False

                curve_points = []
                steps = 100
                for i in range(steps + 1):
                    t = i / steps
                    curve_points.append(bezier_point(points, t))

        draw_control(screen, points)

        if not animating:
            draw_curve(screen, curve_points)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
