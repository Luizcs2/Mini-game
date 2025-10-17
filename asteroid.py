import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
import random

class Asteroid(CircleShape):
    def __init__ (self,x,y,radius):
        super().__init__(x,y,radius)


    def draw(self,surface):
        pygame.draw.circle(surface,(255,255,255),self.position,self.radius,2)

    def update(self,dt):
        self.position += self.velocity * dt

    def Breakoff(self):
        breakoff = random.uniform(20,50)
        vel1 = self.velocity.rotate(breakoff)
        vel2 = self.velocity.rotate(-breakoff)

        asteroid1 = Asteroid(self.position.x,self.position.y,self.radius/2)
        asteroid2 = Asteroid(self.position.x,self.position.y,self.radius/2)

        asteroid1.velocity = vel1
        asteroid2.velocity = vel2




    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            self.Breakoff()






