#!/usr/bin/env python3

import pygame
import math
from eqtree import EquationTree, EquationNode

x_min = -5.0
x_max = 5.0
y_min = -5.0
y_max = 5.0
screen_width = 800
screen_height = 800

def graph_to_screen(graph_coords: tuple[float, float]) -> tuple[float, float]:
    graph_x, graph_y = graph_coords
    return (
        ((graph_x - x_min) / (x_max - x_min)) * screen_width,
        ((-graph_y - y_min) / (y_max - y_min)) * screen_height
    )

eq_string = input('Enter your equation: y=')
equation = EquationTree.from_string(eq_string)

pygame.init()
screen = pygame.display.set_mode((screen_width, screen_height))
clock = pygame.time.Clock()
running = True

# Drawing Graph
resolution = 20.0 # Resolution = points per unit length
axes_width = 2
grid_width = 1
graph_width = 4
def draw_graph(eq: EquationTree):
    screen.fill('white')
    # Axes
    # X-Axis
    pygame.draw.line(screen, 'black', graph_to_screen((x_min, 0)), graph_to_screen((x_max, 0)), axes_width)
    # Y-Axis
    pygame.draw.line(screen, 'black', graph_to_screen((0, y_min)), graph_to_screen((0, y_max)), axes_width)
    # Vertical Grid Lines
    for x in range(math.ceil(x_min), math.floor(x_max)):
        pygame.draw.line(screen, 'black', graph_to_screen((x, y_min)), graph_to_screen((x, y_max)), grid_width)
    # Horizontal Grid Lines
    for y in range(math.ceil(y_min), math.floor(y_max)):
        pygame.draw.line(screen, 'black', graph_to_screen((x_min, y)), graph_to_screen((x_max, y)), grid_width)

    # Graph
    x_values = (x / resolution for x in range(int(x_min * resolution), int(x_max * resolution)))
    # Split x_values into groups of valid chunks
    point_groups = []
    cur_group = []
    for x in x_values:
        try:
            y = eq.eval({'x': x})
            cur_group.append((x, y))
        except ZeroDivisionError:
            point_groups.append(cur_group)
            cur_group = []
    if len(cur_group) > 0:
        point_groups.append(cur_group)
    
    for group in point_groups:
        pygame.draw.lines(screen, 'red', False, [graph_to_screen(point) for point in group], graph_width)
    pygame.display.flip()

draw_graph(equation)

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    clock.tick(60)
pygame.quit()
