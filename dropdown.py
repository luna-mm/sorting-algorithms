import pygame

from button import BUTTON_COLOR, HOVER_COLOR, TEXT_COLOR

class Dropdown:
    """A button that opens a list of algorithms when clicked."""

    def __init__(self, center, size, options, selected, font, upward=False):
        self.rect = pygame.Rect((0, 0), size)
        self.rect.center = center
        self.options = options
        self.selected = selected
        self.font = font
        self.is_open = False
        # One rect per option, stacked below the button
        # direction = 1

        # if upward:
        #     direction = -1
        #
        # self.option_rects = [
        #     self.rect.move(0, direction * (i + 1) * self.rect.height)
        #     for i in range(len(options))
        # ]
        self.upward = upward

    def get_options(self):
        options = []

        for option in self.options:
            if option != self.selected:
                options.append(option)
        return options

    def get_options_rects(self):
        direction = 1

        if self.upward:
            direction = -1

        return [
            self.rect.move(0, direction * (i + 1) * self.rect.height)
            for i in range(len(self.get_options()))
        ]


    def handle_event(self, event):
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            return

        if self.rect.collidepoint(event.pos):
            self.is_open = not self.is_open
        elif self.is_open:
            for option, rect in zip(self.get_options(), self.get_options_rects()):
                if rect.collidepoint(event.pos):
                    self.selected = option
            self.is_open = False  # any other click closes the list

    def draw(self, screen):
        self._draw_item(screen, self.rect, self.get_label(self.selected))

        # Small triangle to show that this is a dropdown
        x, y = self.rect.right - 18, self.rect.centery
        pygame.draw.polygon(
            screen, TEXT_COLOR, [(x - 5, y - 2), (x + 5, y - 2), (x, y + 4)]
        )

        if self.is_open:
            for option, rect in zip(self.get_options(), self.get_options_rects()):
                self._draw_item(screen, rect, self.get_label(option))

    def get_label(self, option):
        if hasattr(option, "FRIENDLY_NAME"):
            return option.FRIENDLY_NAME
        return str(option)

    def _draw_item(self, screen, rect, label):
        hovered = rect.collidepoint(pygame.mouse.get_pos())
        pygame.draw.rect(screen, HOVER_COLOR if hovered else BUTTON_COLOR, rect)
        text = self.font.render(label, True, TEXT_COLOR)
        screen.blit(text, text.get_rect(center=rect.center))