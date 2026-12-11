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

# Bottom bar, for the data and run controls
BOTTOM_BAR_HEIGHT = 60
BOTTOM_BAR_TOP = HEIGHT - BOTTOM_BAR_HEIGHT
BOTTOM_BAR_CENTER = BOTTOM_BAR_TOP + BOTTOM_BAR_HEIGHT // 2

# Fonts
SEMIBOLD_FONT_PATH = Path(__file__).parent / "fonts" / "PlusJakartaSans-SemiBold.ttf"
MIRACODE_FONT_PATH = Path(__file__).parent / "fonts" / "Miracode.ttf"
MATH_FONT_PATH = Path(__file__).parent / "fonts" / "STIXTwoMath-Regular.ttf"
title_font = pygame.font.Font(SEMIBOLD_FONT_PATH, 24)
monospace_font = pygame.font.Font(MIRACODE_FONT_PATH, 24)
math_font = pygame.font.Font(MATH_FONT_PATH, 24)


# Algorithms available
ALGORITHMS = [algorithms.MergeSort, algorithms.InsertionSort, algorithms.HeapSort]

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
paused = False  # True while a running animation is paused

# Time text for each side, filled in when Run is clicked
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

RUN_SIZE = (120, 36)
VISUALIZE_SIZE = (150, 36)
visualize_button = Button(
    "▶ Play", (WIDTH - PADDING - VISUALIZE_SIZE[0], BOTTOM_BAR_CENTER),
    VISUALIZE_SIZE, title_font,
)
run_button = Button(
    "▶ Instant",
    (visualize_button.rect.left - PADDING - RUN_SIZE[0], BOTTOM_BAR_CENTER),
    RUN_SIZE, title_font,
)
# Stop takes the place of Run, which is hidden while a visualization is active
stop_button = Button("■ Stop", run_button.rect.midleft, RUN_SIZE, title_font)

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

def run_instantly(algorithm_class):
    """Sort a copy of data at once. Returns (sorted list, time text)."""
    result, ms = timed_sort(algorithm_class, data.copy())
    return result, f"⌚ {ms:.3f} ms"

def start_visualize(algorithm_class):
    """Start animating algorithm_class on a copy of data.

    Returns (list to draw, Animator or None). Algorithms without a steps()
    method can't be animated yet, so they are sorted at once instead.
    """
    if hasattr(algorithm_class, "steps"):
        shown = data.copy()
        animator = Animator(shown, algorithm_class().steps(shown), ANIMATION_SPEED)
        return shown, animator
    return algorithm_class().algorithm(data.copy()), None

def step_counts(anim, algorithm_class):
    """Text for the comparisons and moves an animation has played so far.

    Moves are swaps (⇄) unless the algorithm writes values instead (↓).
    """
    if getattr(algorithm_class, "MOVE_KIND", "swap") == "write":
        return f"⚐ {anim.comparisons} ↓ {anim.writes}"
    return f"⚐ {anim.comparisons} ⇄ {anim.swaps}"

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
        # The menus are locked while sorting, so labels match the run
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
        if run_button.is_clicked(event) and not is_animating():
            # Use the returned list: Merge Sort builds a new one
            left_data, left_time = run_instantly(left_menu.selected)
            right_data, right_time = run_instantly(right_menu.selected)
            left_big_o = left_menu.selected.BIG_O
            right_big_o = right_menu.selected.BIG_O
        if visualize_button.is_clicked(event) and is_animating():
            paused = not paused  # the button reads Pause or Play meanwhile
        elif visualize_button.is_clicked(event):
            paused = False
            left_data, left_anim = start_visualize(left_menu.selected)
            right_data, right_anim = start_visualize(right_menu.selected)
            # While it plays, the time slot shows comparisons and swaps
            left_time = right_time = NO_TIME
            left_big_o = left_menu.selected.BIG_O
            right_big_o = right_menu.selected.BIG_O
            left_big_o = left_menu.selected.BIG_O
            right_big_o = right_menu.selected.BIG_O
        if stop_button.is_clicked(event) and is_animating():
            # Cancel the visualization and show the unsorted data again
            left_anim = right_anim = None
            paused = False
            left_data = data.copy()
            right_data = data.copy()
            left_time = right_time = NO_TIME

    # Advance each running animation by one frame, unless paused
    if not paused:
        if left_anim is not None:
            left_anim.update()
            left_time = step_counts(left_anim, left_menu.selected)
            if left_anim.done:
                left_anim = None
        if right_anim is not None:
            right_anim.update()
            right_time = step_counts(right_anim, right_menu.selected)
            if right_anim.done:
                right_anim = None

    # The Visualize button doubles as Pause and Play
    if not is_animating():
        visualize_button.label = "▶ Play"
    elif paused:
        visualize_button.label = "▶ Resume"
    else:
        visualize_button.label = "II  Pause"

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
    visualize_button.draw(screen)
    # These are hidden while a visualization is playing or paused
    if not is_animating():
        run_button.draw(screen)
        generate_button.draw(screen)
        data_type_menu.draw(screen)
        data_size_menu.draw(screen)
    else:
        stop_button.draw(screen)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()