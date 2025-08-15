import pygame
import random
from circleshape import *
from constants import *

# Basing asteroid off of CircleShape
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.rotation = 0

    def split(self):
        radius = self.radius
        velocity = self.velocity
        position = self.position
        rotation = self.rotation
        self.kill()
        if radius <= ASTEROID_MIN_RADIUS:
            return
        random_angle = random.uniform(20,50)
        new_radius = radius - ASTEROID_MIN_RADIUS
        velocity_one = velocity.rotate(random_angle)
        velocity_two = velocity.rotate(-random_angle)
        asteroid_one = Asteroid(position.x, position.y, new_radius)
        asteroid_two = Asteroid(position.x, position.y, new_radius)
        asteroid_one.velocity = velocity_one * 1.2
        asteroid_two.velocity = velocity_two * 1.2



    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += (self.velocity * dt)
