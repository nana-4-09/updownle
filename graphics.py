import pygame

TILE_W, TILE_H, GAP = 70, 90, 8
ROWS, COLS = 7, 5
W = COLS * (TILE_W + GAP) + GAP
H = ROWS * (TILE_H + GAP) + GAP

def tile(row, col):
    return pygame.Rect(
        GAP + col * (TILE_W + GAP),
        GAP + row * (TILE_H + GAP),
        TILE_W,
        TILE_H,
    )

# setup a window
pygame.init()
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Updownle")
clock = pygame.time.Clock()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("#232426")

    for row in range(ROWS):
        for col in range(COLS):
            pygame.draw.rect(screen, "#818384", tile(row, col), 2, border_radius=6)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()