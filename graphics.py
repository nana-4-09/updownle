import pygame
 
#setup a window
pygame.init()
screen=pygame.display.set_mode((640,640))
clock=pygame.time.Clock()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("#232426")
    pygame.display.flip()
    clock.tick(60)

pygame.quit()