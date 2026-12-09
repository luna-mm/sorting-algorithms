import pygame

BUTTON_COLOR = (49, 50, 68)  # Surface 0
HOVER_COLOR = (69, 71, 90)  # Surface 1
TEXT_COLOR = (205, 214, 244)  # Text

class Button:
    """A clickable rectangle with a text label."""

    def __init__(self, label, midleft, size, font):
        self.label = label
        self.rect = pygame.Rect((0, 0), size)
        self.rect.midleft = midleft
        self.font = font

    def is_clicked(self, event):
        """Return True if event is a left click on this button."""
        return (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
            and self.rect.collidepoint(event.pos)
        )

    def draw(self, screen):
        hovered = self.rect.collidepoint(pygame.mouse.get_pos())
        pygame.draw.rect(screen, HOVER_COLOR if hovered else BUTTON_COLOR, self.rect)
        text = self.font.render(self.label, True, TEXT_COLOR)
        screen.blit(text, text.get_rect(center=self.rect.center))
