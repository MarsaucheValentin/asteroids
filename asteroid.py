import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20.0, 50.0)
        asteroid1_vector = self.velocity.rotate(angle)
        asteroid2_vector = self.velocity.rotate(angle * -1)
        new_asteroids_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, new_asteroids_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_asteroids_radius)
        asteroid1.velocity = asteroid1_vector * 1.2
        asteroid2.velocity = asteroid2_vector * 1.2
