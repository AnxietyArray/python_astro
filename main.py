import pygame
import sys
from constants import SCREEN_HEIGHT, SCREEN_WIDTH 
from logger import log_state, log_event
from player import Player
from shot import Shot
from asteroids import Asteroid
from asteroidfield import AsteroidField

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {720}")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable) 
    AsteroidField.containers = updatable
    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)
    new_field = AsteroidField()
    new_player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()
        dt = clock.tick(60)/1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
       #for event in pygame.event.get():

        screen.fill("black")
        updatable.update(dt)
        for item in drawable:
            item.draw(screen)
        #new_player.draw(screen)
        pygame.display.flip()
        
        #asteroid interactions
        for i in asteroids:
            #shooting
            for s in shots:
                if s.collides_with(i):
                    log_event("asteroid_shot")
                    i.split() #splits asteroid
                    s.kill()  #removes shot

            #for games over        
            if i.collides_with(new_player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()


if __name__ == "__main__":
    main()
