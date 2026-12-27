import pygame, sys, random

pygame.init()
screen = pygame.display.set_mode((1900, 1000))
screen.fill((255, 255, 255))
pygame.time.delay(100)
cookie = [ 
    [(1,1), (2, 2), (0, 0), (0, 0)]

]

grid = [[0] * 20 for _ in range (10)]
cookie_farbe = (111, 74,47)
aktueller_keks = cookie[0]

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: pygame.quit(); sys.exit()
    for i in range(4):
        pygame.draw.rect(screen, cookie_farbe, (cookie[i][0] * 20, cookie[i][1] * 20, 20, 20))        
