import algorithms
import random
import sys
import pygame

from pathlib import Path
from visualizer import Visualizer
from dropdown import Dropdown
from button import Button

pygame.init()

# Window setup
WIDTH, HEIGHT = 1280, 720
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Algorithm Visualizer")
clock = pygame.time.Clock()

# Color pallete: Catppuccin Mocha, Mauve as accent
BG_COLOR = (30, 30, 46) # Base
BAR_COLOR = (24, 24, 37)  # Mantle
DIVIDER_COLOR = (49, 50, 68) # Surface 0
TEXT_COLOR = (205, 214, 244)  # Text

# Top bar
BAR_HEIGHT = 50

# Bottom bar, for controls such as Shuffle and Go
BOTTOM_BAR_HEIGHT = 60
BOTTOM_BAR_TOP = HEIGHT - BOTTOM_BAR_HEIGHT

# Fonts
SEMIBOLD_FONT_PATH = Path(__file__).parent / "fonts" / "PlusJakartaSans-SemiBold.ttf"
MIRACODE_FONT_PATH = Path(__file__).parent / "fonts" / "Miracode.ttf"
title_font = pygame.font.Font(SEMIBOLD_FONT_PATH, 24)
monospace_font = pygame.font.Font(MIRACODE_FONT_PATH, 24)


# Algorithms available
ALGORITHMS = [algorithms.MergeSort, algorithms.InsertionSort, algorithms.HeapSort]
SHUFFLE = algorithms.FisherYatesShuffle()

# Space around each bar graph
PADDING = 20

# Size of dropdown menus
MENU_SIZE = (240, 36)

# Both sides start with the same data so the comparison is fair
data = random.sample(range(1, 101), 50)
left_data = data.copy()
right_data = data.copy()

# Time text for each side, a placeholder until sorts are timed
left_time = "⌚ --"
right_time = "⌚ --"

""" Screen Elements"""
visualizer = Visualizer(
    WIDTH // 2 - 2 * PADDING, BOTTOM_BAR_TOP - BAR_HEIGHT - 2 * PADDING
)

left_menu = Dropdown(
        (PADDING + MENU_SIZE[0] // 2, BAR_HEIGHT // 2), MENU_SIZE,
        ALGORITHMS, algorithms.MergeSort, title_font,
    )
    
right_menu = Dropdown(
    (WIDTH // 2 + PADDING + MENU_SIZE[0] // 2, BAR_HEIGHT // 2), MENU_SIZE,
    ALGORITHMS, algorithms.InsertionSort, title_font,
)

shuffle_button = Button(
    "↩ Shuffle", (PADDING, BOTTOM_BAR_TOP + BOTTOM_BAR_HEIGHT // 2), (140, 36), title_font
)

GO_SIZE = (100, 36)
go_button = Button(
    "▶ Go", (WIDTH - PADDING - GO_SIZE[0], shuffle_button.rect.centery),
    GO_SIZE, title_font,
)

SENTINEL = True
while SENTINEL:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            SENTINEL = False
        left_menu.handle_event(event)
        right_menu.handle_event(event)
        if shuffle_button.is_clicked(event):
            SHUFFLE.algorithm(data)
            left_data = data.copy()
            right_data = data.copy()
        if go_button.is_clicked(event):
            # Use the returned list: Merge Sort builds a new one
            left_data = left_menu.selected().algorithm(data.copy())
            right_data = right_menu.selected().algorithm(data.copy())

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

    # Time, at the right edge of each half
    for label, right_edge in ((left_time, WIDTH // 2), (right_time, WIDTH)):
        text = monospace_font.render(label, True, TEXT_COLOR)
        screen.blit(
            text, text.get_rect(midright=(right_edge - PADDING, BAR_HEIGHT // 2))
        )

    left_menu.draw(screen)
    right_menu.draw(screen)
    shuffle_button.draw(screen)
    go_button.draw(screen)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()