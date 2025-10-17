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



def main():
    print("Starting Asteroids!")

    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    fps = pygame.time.Clock()
    dt = 0

    player_instance = Player(x,y)


    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False


        dt = (fps.tick(60)/1000)
        screen.fill((0,0,0))
        player_instance.update(dt)
        player_instance.draw(screen)
        pygame.display.flip()





if __name__ == "__main__":
    main()
