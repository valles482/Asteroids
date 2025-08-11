from constants import *
import pygame
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from circleshape import shot

def main():
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    Asteroid.containers = (updatable, drawable, asteroids)
    shot.containers = (updatable, drawable, shots)
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()

    print("Starting Asteroids!")
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    x = 1
    while x == 1:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                x = 0
        screen.fill((0, 0, 0))
        updatable.update(dt)
        
        # Check for collisions between player and asteroids
        for asteroid in asteroids:
            if player.check_for_collision(asteroid):
                print("Game over!")
                exit()

        for asteroid in asteroids:
            for bullet in shots:
                if asteroid.check_for_collision(bullet):
                    asteroid.split()
                    bullet.kill()
                    break
        
        for drawable_obj in drawable:
            drawable_obj.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000.0

if __name__ == "__main__":
    main()
