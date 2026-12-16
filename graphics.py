import pygame
import logic

#for calculating width and height of tiles and screen
TILE_W, TILE_H, GAP, MSG_H = 70, 90, 8, 70
ROWS, COLS = 7, 5
W = COLS * (TILE_W + GAP) + GAP
H = (ROWS * (TILE_H + GAP) + GAP) + MSG_H
GREEN = "#538d4e"
GREY = "#3a3a3c"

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
small_font = pygame.font.Font(None,28)
clock = pygame.time.Clock()

#renders a letter and centers it on a tile's rectangle
def draw_letter(letter, rect):
    text = font.render(letter.upper(), True, "white")
    screen.blit(text, text.get_rect(center=rect.center))

running = True
current = ""   # the letters the player has typed so far
guesses = []   # stores past guesses
answer = logic.choosew()

won = False

def arrowup(rect):
    up=pygame.draw.polygon(screen, "white", [(rect.centerx, rect.top + 6), (rect.centerx - 8, rect.top + 18),  (rect.centerx + 8, rect.top + 18)])

def arrowdown(rect):
    down=pygame.draw.polygon(screen, "white", [(rect.centerx, rect.top + 77), (rect.centerx - 8, rect.top + 65),  (rect.centerx + 8, rect.top + 65)])

while running:
    
    for event in pygame.event.get():
        #to close the window with x
        if event.type == pygame.QUIT:
            running = False
        #typing
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE and won == False:
                current = current[:-1]
            elif event.key == pygame.K_RETURN:
                if won == True:
                    guesses=[]
                    won = False
                    current = ""
                    answer = logic.choosew()
                elif won == False and len(guesses) == ROWS:
                    guesses=[]
                    current = ""
                    answer = logic.choosew()
                elif won == False and len(current) == COLS:
                    guesses.append((current, logic.buildhints(answer, current)))
                    if answer == current:
                        won = True
                    current = ""            
            elif event.unicode.isalpha() and len(current) < COLS and won == False and len(guesses) < ROWS:
                current += event.unicode.lower()

    screen.fill("#232426")

    #drawing the grid
    for row in range(ROWS):
        for col in range(COLS):
            pygame.draw.rect(screen, "#818384", tile(row, col), 2, border_radius=6)

    #drawing the letters being typed, on the row after the past guesses
    for col, letter in enumerate(current):
        draw_letter(letter, tile(len(guesses), col))

    #drawing past guesses, each on its own row
    for row, (word, hints) in enumerate(guesses):
        for col, (letter, hint) in enumerate(zip(word, hints)):
            if hint.isalpha():
                pygame.draw.rect(screen, GREEN, tile(row, col), border_radius=6)
            elif hint == "↑":
                pygame.draw.rect(screen, GREY, tile(row, col), border_radius=6)
                arrowup(tile(row,col))
            elif hint == "↓":
                pygame.draw.rect(screen, GREY, tile(row, col), border_radius=6)
                arrowdown(tile(row,col))
            draw_letter(letter, tile(row, col))
    
    if won == True:
        winmessage = small_font.render(f"You've guessed the word! It was {answer}!", True, "white")
        restartmessage = small_font.render("Press enter to restart.", True, "white")
        screen.blit(winmessage, winmessage.get_rect(center=(W // 2, H - 50)))
        screen.blit(restartmessage, restartmessage.get_rect(center=(W // 2, H - 20)))
    elif len(guesses) == ROWS:
        losemessage = small_font.render(f"You've lost! The word was {answer}!", True, "white")
        restartmessage = small_font.render("Press enter to restart.", True, "white")
        screen.blit(losemessage, losemessage.get_rect(center=(W // 2, H - 50)))
        screen.blit(restartmessage, restartmessage.get_rect(center=(W // 2, H - 20)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()