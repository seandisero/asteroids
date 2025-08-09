import pygame

from circleshape import CircleShape
from constants import PLAYER_SHOT_SPEED

class Shot(CircleShape):
    def __init__(self, x, y, radius, rotation):
        super().__init__(x, y, radius)
        self.rotation = rotation
        self.forward = pygame.Vector2(0, 1).rotate(self.rotation)
        
    def update(self, dt):
        self.position += self.forward * PLAYER_SHOT_SPEED * dt 
    
    def draw(self, screen):
        pygame.draw.circle(screen, 'white', self.position, self.radius, 2)

