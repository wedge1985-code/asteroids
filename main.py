import pygame
import sys

from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state
from logger import log_event
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot


def main():
   print("Starting Asteroids with pygame version:" + pygame.version.ver)
   print(f"Screen width: {SCREEN_WIDTH}")
   print(f"Screen height: {SCREEN_HEIGHT}")
   pygame.init()

   updatable = pygame.sprite.Group()
   drawable = pygame.sprite.Group()
   asteroids = pygame.sprite.Group()
   shots = pygame.sprite.Group()

   Player.containers = (updatable, drawable)
   Asteroid.containers = (updatable, drawable, asteroids)
   AsteroidField.containers = (updatable)
   Shot.containers = (updatable, drawable, shots)

   field = AsteroidField()

   screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
   x = SCREEN_WIDTH / 2
   y = SCREEN_HEIGHT / 2
   user = Player(x,y)

   updatable.add(user)
   drawable.add(user)

   clock = pygame.time.Clock()
   dt = 0



   while True:
      log_state()
      for event in pygame.event.get():
         if event.type == pygame.QUIT:
            return

      screen.fill("black")
      updatable.update(dt)
      
      for item in drawable:
         item.draw(screen)
      
      for asteroid in asteroids:
         if asteroid.collides_with(user):
              log_event("player_hit")
              print("Game over!")
              sys.exit()

         for bullet in shots:
            if asteroid.collides_with(bullet):
               log_event("asteroid_shot")
               asteroid.split()
               bullet.kill()

      pygame.display.flip()
      dt = clock.tick(60) /1000
      

   


if __name__ == "__main__":
    	main()
