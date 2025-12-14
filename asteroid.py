from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH,
        )
    
    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        new_angle = random.uniform(20,50)
        new_1 = Asteroid(self.position.x, self.position.y, self.radius-ASTEROID_MIN_RADIUS)
        new_2 = Asteroid(self.position.x, self.position.y, self.radius-ASTEROID_MIN_RADIUS)
        new_1.velocity = self.velocity.rotate(new_angle) * 1.2
        new_2.velocity = self.velocity.rotate(-new_angle) * 1.2


    def get_score_value(self):
        if (self.radius//ASTEROID_MIN_RADIUS) == 3: # Largest asteroid
            return 10
        elif (self.radius//ASTEROID_MIN_RADIUS) == 2: # Medium asteroid
            return 20
        elif (self.radius//ASTEROID_MIN_RADIUS) == 1: # Smallest asteroid
            return 30
        return 0
