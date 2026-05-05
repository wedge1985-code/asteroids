from circleshape import CircleShape
import pygame 
import random

from logger import log_state
from logger import log_event

from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)

    def draw(self, screen):
        colour = "white"
        pygame.draw.circle(screen, colour, self.position, self.radius, LINE_WIDTH)
        

    def split(self):
        old_radius = self.radius
        old_velocity = self.velocity
        position = self.position
        self.kill()
        if old_radius <= ASTEROID_MIN_RADIUS:
            return

        else:
            log_event("asteroid_split")
            angle = random.uniform(20,50)
            velocity_a = old_velocity.rotate(angle)
            velocity_b = old_velocity.rotate(-angle)

            new_radius = old_radius - ASTEROID_MIN_RADIUS

            asteroid_a = Asteroid(position.x, position.y, new_radius)
            asteroid_b = Asteroid(position.x, position.y, new_radius)
            asteroid_a.velocity = velocity_a * 1.2
            asteroid_b.velocity = velocity_b * 1.2



    def update(self, dt):
        speed = self.velocity * dt
        self.position += speed