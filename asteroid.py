import pygame
from logger import log_event
import random
from constants import *
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20,50)
        velocity_a = self.velocity.rotate(angle) * 1.2
        velocity_b = self.velocity.rotate(-angle) * 1.2
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid_a = Asteroid(
            self.position[0], 
            self.position[1], 
            new_radius
        )
        asteroid_a.velocity = velocity_a
        asteroid_b = Asteroid(
            self.position[0], 
            self.position[1], 
            new_radius
        )
        asteroid_b.velocity = velocity_b
    
    def draw(self, screen):
        pygame.draw.circle(
            screen, "white", 
            self.position, 
            self.radius, 
            LINE_WIDTH
        )
    
    def update(self, dt):
        self.position += self.velocity * dt
    