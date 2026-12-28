import  pygame as py
import sys
import pygame_gui

py.init()

screen = py.display.set_mode((1900, 1000))
clock = py.time.Clock()
start = True
manager = pygame_gui.UIManager((800, 600))


while start:
    for event in py.event.get():
        if event.type == py.QUIT: sys.exit()

screen.fill("255, 255, 255")
py.display.flip()