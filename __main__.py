import algorithms
import random
import sys
import pygame

from pathlib import Path
from visualizer import Visualizer
from dropdown import Dropdown

pygame.init()


# Window setup
WIDTH, HEIGHT = 1000, 600
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Algorithm Visualizer")
clock = pygame.time.Clock()

# Color pallete: Catppuccin Mocha, Mauve as accent
BG_COLOR = (30, 30, 46) # Base
DIVIDER_COLOR = (203, 166, 247) # Mauve
BAR_COLOR = (24, 24, 37)  # Mantle
TEXT_COLOR = (205, 214, 244)  # Text

# Top bar
BAR_HEIGHT = 50

# Bottom bar, for controls such as Shuffle and Go
BOTTOM_BAR_HEIGHT = 60
BOTTOM_BAR_TOP = HEIGHT - BOTTOM_BAR_HEIGHT

# Fonts
SEMIBOLD_FONT_PATH = Path(__file__).parent / "fonts" / "PlusJakartaSans-SemiBold.ttf"
title_font = pygame.font.Font(SEMIBOLD_FONT_PATH, 24)

# Algorithms available
ALGORITHMS = [algorithms.MergeSort, algorithms.InsertionSort, algorithms.HeapSort]

# Space around each bar graph
PADDING = 20

# Size of dropdown menus
MENU_SIZE = (240, 36)

# Both sides start with the same data so the comparison is fair
data = random.sample(range(1, 101), 50)
left_data = data.copy()
right_data = data.copy()

""" Screen Elements"""
visualizer = Visualizer(
    WIDTH // 2 - 2 * PADDING, BOTTOM_BAR_TOP - BAR_HEIGHT - 2 * PADDING
)

left_menu = Dropdown(
        (WIDTH // 4, BAR_HEIGHT // 2), MENU_SIZE,
        ALGORITHMS, algorithms.MergeSort, title_font,
    )
    
right_menu = Dropdown(
    (3 * WIDTH // 4, BAR_HEIGHT // 2), MENU_SIZE,
    ALGORITHMS, algorithms.InsertionSort, title_font,
)

SENTINEL = True
while SENTINEL:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            SENTINEL = False
        left_menu.handle_event(event)
        right_menu.handle_event(event)

    # Clear the screen
    screen.fill(BG_COLOR)

    # Title Bar
    pygame.draw.rect(screen, BAR_COLOR, (0, 0, WIDTH, BAR_HEIGHT))

    # Bottom Bar
    pygame.draw.rect(
        screen, BAR_COLOR, (0, BOTTOM_BAR_TOP, WIDTH, BOTTOM_BAR_HEIGHT)
    )

    # Divider
    pygame.draw.line(
        screen, DIVIDER_COLOR, (WIDTH // 2, 0), (WIDTH // 2, BOTTOM_BAR_TOP), 2
    )

    # Bar graphs, one in each half
    graph_top = BAR_HEIGHT + PADDING
    screen.blit(visualizer.render(left_data), (PADDING, graph_top))
    screen.blit(visualizer.render(right_data), (WIDTH // 2 + PADDING, graph_top))

    left_menu.draw(screen)
    right_menu.draw(screen)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()