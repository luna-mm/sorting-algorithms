import algorithms
import random
import sys
import pygame
import time
from generate_data import generate_data, data_types, data_sizes

from pathlib import Path
from visualizer import Visualizer
from dropdown import Dropdown
from button import Button
from animator import Animator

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
MATH_FONT_PATH = Path(__file__).parent / "fonts" / "STIXTwoMath-Regular.ttf"
title_font = pygame.font.Font(SEMIBOLD_FONT_PATH, 24)
monospace_font = pygame.font.Font(MIRACODE_FONT_PATH, 24)
math_font = pygame.font.Font(MATH_FONT_PATH, 24)


# Algorithms available
ALGORITHMS = [algorithms.MergeSort, algorithms.InsertionSort, algorithms.HeapSort]
SHUFFLE = algorithms.FisherYatesShuffle

# Space around each bar graph
PADDING = 20

# Size of dropdown menus
MENU_SIZE = (240, 36)

# Both sides start with the same data so the comparison is fair
data = generate_data(100, "random")
left_data = data.copy()
right_data = data.copy()

# Animation: a sort with a steps() method is played back frame by frame
ANIMATION_SPEED = 4.0  # higher is faster
left_anim = right_anim = None  # the running animation on each side, if any

# Time text for each side, filled in when Go is clicked
NO_TIME = "--"
left_time = NO_TIME
right_time = NO_TIME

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

# Complexity of whatever each side's time refers to
left_big_o = left_menu.selected.BIG_O
right_big_o = right_menu.selected.BIG_O

shuffle_button = Button(
    "↩ Shuffle", (PADDING, BOTTOM_BAR_TOP + BOTTOM_BAR_HEIGHT // 2), (140, 36), title_font
)

GO_SIZE = (100, 36)
go_button = Button(
    "▶ Go", (WIDTH - PADDING - GO_SIZE[0], shuffle_button.rect.centery),
    GO_SIZE, title_font,
)

data_type_menu = Dropdown(
    (120, BOTTOM_BAR_TOP + BOTTOM_BAR_HEIGHT // 2),
    (200, 36),
    data_types,
    "random",
    title_font,
    upward=True
)

data_size_menu = Dropdown(
    (300, BOTTOM_BAR_TOP + BOTTOM_BAR_HEIGHT // 2),
    (130, 36),
    data_sizes,
    100,
    title_font,
    upward=True
)

generate_button = Button(
    "Generate Data",
    (400, BOTTOM_BAR_TOP + BOTTOM_BAR_HEIGHT // 2),
    (220, 36),
    title_font
)

def timed_sort(algorithm_class, arr):
    """Sort arr and return (result, elapsed milliseconds)."""
    sorter = algorithm_class()
    start = time.perf_counter()
    result = sorter.algorithm(arr)
    elapsed = (time.perf_counter() - start) * 1000
    return result, elapsed

def start_run(algorithm_class):
    """Start sorting a copy of data with algorithm_class.

    Returns (list to draw, Animator or None, time text). Algorithms without a
    steps() method are sorted at once, so they have no Animator.
    """
    result, ms = timed_sort(algorithm_class, data.copy())
    time_text = f"⌚ {ms:.3f} ms"
    if hasattr(algorithm_class, "steps"):
        shown = data.copy()
        animator = Animator(shown, algorithm_class().steps(shown), ANIMATION_SPEED)
        return shown, animator, time_text
    return result, None, time_text

def is_animating():
    return left_anim is not None or right_anim is not None

def render_side(arr, anim):
    if anim is None:
        return visualizer.render(arr)
    return visualizer.render(arr, anim.compare, anim.swap)

SENTINEL = True
while SENTINEL:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            SENTINEL = False
        previous = (left_menu.selected, right_menu.selected)
        # The algorithm menus are locked while sorting, so labels match the run
        if not is_animating():
            left_menu.handle_event(event)
            right_menu.handle_event(event)
        data_type_menu.handle_event(event)
        data_size_menu.handle_event(event)

        if generate_button.is_clicked(event) and not is_animating():
            data = generate_data(
            data_size_menu.selected,
            data_type_menu.selected
            )

            left_data = data.copy()
            right_data = data.copy()

            left_time = NO_TIME
            right_time = NO_TIME

            left_big_o = left_menu.selected.BIG_O
            right_big_o = right_menu.selected.BIG_O
        # A time no longer applies once its algorithm changes
        if left_menu.selected != previous[0]:
            left_time = NO_TIME
            left_big_o = left_menu.selected.BIG_O
        if right_menu.selected != previous[1]:
            right_time = NO_TIME
            right_big_o = right_menu.selected.BIG_O
        if shuffle_button.is_clicked(event) and not is_animating():
            data, ms = timed_sort(SHUFFLE, data)
            left_data = data.copy()
            right_data = data.copy()
            left_time = f"⇄ {ms:.3f} ms"
            right_time = f"⇄ {ms:.3f} ms"
            left_big_o = right_big_o = SHUFFLE.BIG_O
            # SHUFFLE.algorithm(data)
            # left_data = data.copy()
            # right_data = data.copy()
            # left_time = right_time = NO_TIME
        if go_button.is_clicked(event) and not is_animating():
            left_data, left_anim, left_time = start_run(left_menu.selected)
            right_data, right_anim, right_time = start_run(right_menu.selected)
            left_big_o = left_menu.selected.BIG_O
            right_big_o = right_menu.selected.BIG_O

    # Advance each running animation by one frame
    if left_anim is not None:
        left_anim.update()
        if left_anim.done:
            left_anim = None
    if right_anim is not None:
        right_anim.update()
        if right_anim.done:
            right_anim = None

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
    screen.blit(render_side(left_data, left_anim), (PADDING, graph_top))
    screen.blit(render_side(right_data, right_anim), (WIDTH // 2 + PADDING, graph_top))

    # Time at the right edge of each half, with its complexity to the left
    for big_o, label, right_edge in (
        (left_big_o, left_time, WIDTH // 2),
        (right_big_o, right_time, WIDTH),
    ):
        time_text = monospace_font.render(label, True, TEXT_COLOR)
        time_rect = time_text.get_rect(
            midright=(right_edge - PADDING, BAR_HEIGHT // 2)
        )
        screen.blit(time_text, time_rect)

        big_o_text = math_font.render(big_o, True, TEXT_COLOR)
        screen.blit(
            big_o_text,
            big_o_text.get_rect(midright=(time_rect.left - PADDING, time_rect.centery)),
        )

    left_menu.draw(screen)
    right_menu.draw(screen)
    # shuffle_button.draw(screen)
    go_button.draw(screen)
    generate_button.draw(screen)
    data_type_menu.draw(screen)
    data_size_menu.draw(screen)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()