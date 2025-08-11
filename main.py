from constants import *
import pygame

def main():
    print("Starting Asteroids!")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    x = 1
    while x == 1:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                x = 0
    pygame.display.fill((0, 0, 0))
    pygame.display.flip()

if __name__ == "__main__":
    main()
