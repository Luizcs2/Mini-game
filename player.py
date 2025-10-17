from circleshape import CircleShape

from constants import PLAYER_RADIUS , PLAYER_TURN_SPEED ,PLAYER_SPEED , PLAYER_SHOOT_SPEED, PLAYER_SHOOT_INTERVAL
import pygame
from shot import Shot

class Player(CircleShape):
    def __init__ (self,x,y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.__lastshot = 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def rotate(self,dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self,dt):
        keys = pygame.key.get_pressed()
        self.__lastshot += dt

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_SPACE]:
            self.Shoot()

    def move(self,dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt


    def Shoot(self):
        if self.__lastshot >= PLAYER_SHOOT_INTERVAL:
            foward = (pygame.Vector2(0,1).rotate(self.rotation))
            tip = self.position + foward * self.radius

            shot = Shot(tip.x,tip.y)
            shot.velocity =  foward * PLAYER_SHOOT_SPEED

            self.__lastshot = 0




