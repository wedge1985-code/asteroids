from circleshape import CircleShape
import pygame 
from constants import LINE_WIDTH


class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)

    def draw(self, screen):
        colour = "white"
        pygame.draw.circle(screen, colour, self.position, self.radius, LINE_WIDTH)
        

    def update(self, dt):
        speed = self.velocity * dt
        self.position += speed