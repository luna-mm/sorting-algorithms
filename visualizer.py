import pygame

DEFAULT_COLOR = (203, 166, 247)  # Catppuccin Mocha Mauve


class Visualizer:
    """Turns an array of non-negative numbers into a bar graph."""

    def __init__(self, width, height, color=DEFAULT_COLOR):
        self.width = width
        self.height = height
        self.color = color

    def render(self, arr):
        """Return a new Surface with one bar per number in arr."""
        surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        if not arr:
            return surface

        largest = max(arr) or 1  # avoid dividing by zero if all values are 0
        count = len(arr)

        for i, value in enumerate(arr):
            # Integer edges spread leftover pixels evenly across the bars
            left = i * self.width // count
            right = (i + 1) * self.width // count
            bar_width = max(right - left, 1)
            if bar_width > 2:
                bar_width -= 1  # small gap between bars

            bar_height = round(value / largest * self.height)
            top = self.height - bar_height  # bars grow up from the bottom
            surface.fill(self.color, (left, top, bar_width, bar_height))

        return surface
