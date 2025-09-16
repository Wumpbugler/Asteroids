import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        
    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, 2)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        split_angle = random.uniform(20, 50)
        right_split = self.velocity.rotate(split_angle)
        left_split = self.velocity.rotate(0 - split_angle)
        smol = self.radius - ASTEROID_MIN_RADIUS
        right = Asteroid(self.position[0], self.position[1], smol)
        left = Asteroid(self.position[0], self.position[1], smol)
        right.velocity = right_split
        left.velocity = left_split