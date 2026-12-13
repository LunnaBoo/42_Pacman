import pygame
from pygame.locals import *
from sys import exit
from .constants import *
from .ConfigParser import ConfigParser


class GameController:
    def __init__(self, config: ConfigParser):
        pygame.init()
        if config.fullscreen is False:
            self.screen = pygame.display.set_mode(SCREEN_SIZE, 0, 32)
        else:
            self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.background = None
        self.config = config

    def setBackground(self) -> None:
        self.background = pygame.surface.Surface(SCREEN_SIZE).convert()
        self.background.fill(BLACK)

    def startGame(self) -> None:
        self.setBackground()

    def update(self) -> None:
        self.checkEvents()
        self.render()

    def checkEvents(self) -> None:
        for event in pygame.event.get():
            if event.type == QUIT:
                exit()

    def render(self) -> None:
        pygame.display.update()
