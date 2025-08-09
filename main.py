import pygame
from pygame.display import update

from asteroidfield import AsteroidField
from constants import *
from player import Player
from asteroid import Asteroid
from shot import Shot

def main():
    pygame.init()

    clock = pygame.time.Clock()
    dt = 0

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    asteroids = pygame.sprite.Group()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)

    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()

    while True:
        screen.fill('black')

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        for obj in updatable:
            obj.update(dt)
        
        for obj in drawable:
            obj.draw(screen)
        
        for obj in asteroids:
            if obj.overlap(player):
                print('Game Over!')
                return
        
        for a in asteroids:
            for s in shots:
                if a.overlap(s):
                    a.kill()
                    s.kill()

        # player.draw(screen)
        # player.update(dt)

        f_time = clock.tick(60)
        dt = f_time/1000

        pygame.display.flip()


    # print('Starting Asteroids!')
    # print(f'Screen width: {SCREEN_WIDTH}')
    # print(f'Screen height: {SCREEN_HEIGHT}')

if __name__ == "__main__":
    main()
