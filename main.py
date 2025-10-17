from constants import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    ASTEROID_MIN_RADIUS,
    ASTEROID_KINDS,
    ASTEROID_SPAWN_RATE,
    ASTEROID_MAX_RADIUS,
)
import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
import pygame
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print("Starting Asteroids!")

    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    updatable = pygame.sprite.Group()
    drawable  = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    field      = pygame.sprite.Group()
    shots     = pygame.sprite.Group()

    Shot.containers = (shots,updatable,drawable)
    Player.containers = (updatable,drawable)
    Asteroid.containers =(asteroids,updatable,drawable)
    AsteroidField.containers = (updatable)

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    fps = pygame.time.Clock()
    dt = 0
    player1 = Player(x,y)
    AsteroidField()

    gameover = False
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        dt = (fps.tick(60)/1000)
        screen.fill((0,0,0))

        if not gameover:
            updatable.update(dt)

            for shot in shots:
                for asteroid in asteroids:
                    if asteroid.collision(player1) == True:
                        gameover = True
                        break
                    if asteroid.collision(shot) == True:
                        asteroid.split()
                        shot.kill()


            for sprite in drawable:
                sprite.draw(screen)
        else:
            font = pygame.font.Font(None, 72)
            text_surface = font.render("GAME OVER", True, (255, 0, 0))

            screen.blit(text_surface, (SCREEN_WIDTH / 2 - 200, SCREEN_HEIGHT / 2 - 50))
            pygame.display.flip()
            pygame.time.wait(3000)
            running=False

        pygame.display.flip()

if __name__ == "__main__":
    main()
