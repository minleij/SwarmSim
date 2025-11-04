import sys
import pprint
from sim_utils import Coord
import pygame

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

class World:
    def __init__(self, preset):
        self.preset = preset
        self.border_rect = None
        self.walls = []
        self._init_preset(preset)

    def _init_preset(self, preset):
        if preset == 'small_square':
            self.border_rect = pygame.Rect(200, 150, 400, 400)
        elif preset == 'medium_square':
            self.border_rect = pygame.Rect(100, 100, 800, 500)
        elif preset == 'large_square':
            self.border_rect = pygame.Rect(50, 50, 1100, 600)
        elif preset == 'labyrinth_small':
            self.border_rect = pygame.Rect(200, 150, 400, 400)
            self.walls = [
                pygame.Rect(400, 250, 20, 250),
                pygame.Rect(400, 250, 100, 20),
                pygame.Rect(200, 350, 200, 20)
            ]
        elif preset == 'labyrinth_medium':
            self.border_rect = pygame.Rect(100, 100, 800, 500)
            self.walls = [
                pygame.Rect(200, 100, 20, 400),
                pygame.Rect(400, 300, 400, 20),
                pygame.Rect(600, 400, 20, 300),
                pygame.Rect(300, 500, 400, 20)
            ]
        elif preset == 'labyrinth_large':
            self.border_rect = pygame.Rect(50, 50, 1100, 600)
            self.walls = [
                pygame.Rect(200, 50, 20, 500),
                pygame.Rect(400, 300, 500, 20),
                pygame.Rect(900, 100, 20, 400),
                pygame.Rect(600, 600, 400, 20),
                pygame.Rect(50, 400, 300, 20)
            ]

    def is_inside(self, pos):
        # Check if pos is inside border and not inside any wall
        if not self.border_rect.collidepoint(pos):
            return False
        for wall in self.walls:
            if wall.collidepoint(pos):
                return False
        return True

    def draw(self, screen):
        # Fill everything black
        screen.fill(BLACK)
        # Draw allowed area (white)
        pygame.draw.rect(screen, WHITE, self.border_rect)
        # Draw walls (black)
        for wall in self.walls:
            pygame.draw.rect(screen, BLACK, wall)
    