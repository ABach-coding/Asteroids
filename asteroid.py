import pygame
import random
from logger import log_event 
from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        return pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, time_delay: float) -> None:
        self.position += self.velocity * time_delay

    def split(self) -> int:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return 300
        log_event("asteroid_split")
        split_angle = random.uniform(20, 50)
        speed_up = 1.2
        upper_velocity = self.velocity.rotate(split_angle) * speed_up
        lower_velocity = self.velocity.rotate(-split_angle) * speed_up
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        first_new_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        first_new_asteroid.velocity = upper_velocity
        second_new_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        second_new_asteroid.velocity = lower_velocity
        # returns the score for hitting that asteroid,the bigger the asteroid, the lower the score for hitting it
        return 400 - (self.radius // ASTEROID_MIN_RADIUS) * 100 