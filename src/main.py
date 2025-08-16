import pygame
from random import randrange

gravity: pygame.Vector2 = pygame.Vector2(0, 100)

pygame.init()

width = 800
height = 600

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("BALLS")
clock = pygame.time.Clock()

running = True
dt = 0


    

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill("black")

    pygame.display.flip()
    dt = clock.tick(60) / 1000
    
pygame.quit()