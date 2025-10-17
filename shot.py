import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS

class Shot(CircleShape):
    def __init__(self,x, y):
        super().__init__(x,y, SHOT_RADIUS)
        self.__shotr = SHOT_RADIUS


    def draw(self,surface):
        pygame.draw.circle(surface,(0, 255, 0),self.position,self.__shotr, 1)

    def update(self,dt):
        self.position += self.velocity * dt
