import pygame

#for calculating width and height of tiles and screen
TILE_W, TILE_H, GAP = 70, 90, 8
ROWS, COLS = 7, 5
W = COLS * (TILE_W + GAP) + GAP
H = ROWS * (TILE_H + GAP) + GAP

#for height and width of tile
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
font = pygame.font.Font(None, 52)
clock = pygame.time.Clock()

#renders a letter and centers it on a tile's rectangle
def draw_letter(letter, rect):
    text = font.render(letter.upper(), True, "white")
    screen.blit(text, text.get_rect(center=rect.center))

running = True

while running:
    #to close the window with x
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("#232426")

    #drawing the grid
    for row in range(ROWS):
        for col in range(COLS):
            pygame.draw.rect(screen, "#818384", tile(row, col), 2, border_radius=6)

    #test letter in the first tile only
    draw_letter("a", tile(0, 0))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()