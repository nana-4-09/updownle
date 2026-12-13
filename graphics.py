import pygame

TILE_W, TILE_H, GAP = 70, 90, 8
ROWS, COLS = 7, 5

def tile_rect(row, col):
    x = GAP + col * (TILE_W + GAP)
    y = GAP + row * (TILE_H + GAP)
    return pygame.Rect(x, y, TILE_W, TILE_H)

# setup a window
pygame.init()
W = COLS * (TILE_W + GAP) + GAP
H = ROWS * (TILE_H + GAP) + GAP
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Updownle")
clock = pygame.time.Clock()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("#232426")

    # one row of 5 empty tiles
    for col in range(COLS):
        pygame.draw.rect(screen, "#818384", tile_rect(0, col), 2, border_radius=6)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()