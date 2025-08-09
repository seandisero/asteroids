import pygame
import random
from constants import ASTEROID_MIN_RADIUS
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        
    def draw(self, screen):
        pygame.draw.circle(screen, 'white', self.position, self.radius, 2)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def overlap(self, other: CircleShape):
        dist = pygame.Vector2.distance_to(self.position, other.position)
        if dist < self.radius + other.radius:
            return True
        return False
    
    def kill(self) -> None:
        super().kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        angle = random.uniform(20, 50)
        vector_a = self.velocity.rotate(angle)
        vector_b = self.velocity.rotate(-angle)
        ast_1 = Asteroid(self.position[0], self.position[1], self.radius - ASTEROID_MIN_RADIUS)
        ast_2 = Asteroid(self.position[0], self.position[1], self.radius - ASTEROID_MIN_RADIUS)
        ast_1.velocity = vector_a * 1.2
        ast_2.velocity = vector_b * 1.2
