import pygame, sys, random

pygame.init()
screen = pygame.display.set_mode((1900, 1000))

pygame.time.delay(100)

cookie_farbe = (111, 74,47)

def draw():
    screen.fill("#cd0e0efb")

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
             pygame.quit(); sys.exit()
    draw
    