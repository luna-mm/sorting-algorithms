import algorithms
import sys
import pygame

pygame.init()

# // Window setup //
WIDTH, HEIGHT = 1000, 600
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Algorithm Visualizer")
clock = pygame.time.Clock()

# // Color pallete: Catppuccin Mocha, Mauve as accent
BG_COLOR = (30, 30, 46)
DIVIDER_COLOR = (203, 166, 247)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Clear the screen
    screen.fill(BG_COLOR)

    pygame.draw.line(
        screen, DIVIDER_COLOR, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 2
    )

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()