import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_state, log_event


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
        else:
            log_event("asteroid_split")
            randomised = random.uniform(20, 50)
            rotated_asteroid_one = self.velocity.rotate(randomised)
            rotated_asteroid_two = self.velocity.rotate(-randomised)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            smaller_asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
            smaller_asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
            smaller_asteroid_1.velocity = rotated_asteroid_one * 1.2
            smaller_asteroid_2.velocity = rotated_asteroid_two * 1.2

