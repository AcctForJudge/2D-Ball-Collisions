import pygame
from random import randrange

gravity_y = 9.8
bounce_stop = 0.3 # stop bouncing after colliding
class Ball2D:
    def __init__(self, mass: float, radius: float, pos: pygame.Vector2, color: pygame.Color, bounce: float = 0.5):
        self.mass = mass
        self.radius = radius
        self.pos = pos
        self.color = color
        self.velocity = pygame.Vector2(0, 0)
        self.bounce = bounce
    
    def process(self, delta_time):
        pygame.draw.circle(screen, self.color, self.pos, self.radius)

        # gravity
        if self.pos.y < height - self.radius:
            self.velocity.y += gravity_y
        
        # wall collision
        else:
            if self.velocity.y > bounce_stop:
                self.velocity.y *= -self.bounce
            else:
                if abs(self.velocity.y) <= bounce_stop:
                    self.velocity.y = 0
        if self.pos.x > width - self.radius:
            if self.velocity.x > bounce_stop:
                self.velocity.x *= -self.bounce
            else:
                if abs(self.velocity.x) <= bounce_stop:
                    self.velocity.x = 0
        
        
        # move position
        self.pos += self.velocity * delta_time
        
        # clamp to stay withing bounds
        if self.pos.x + self.radius > width:
            self.pos.x = width - self.radius
        elif self.pos.x - self.radius < 0:
            self.pos.x = self.radius
        if self.pos.y + self.radius > height:
            self.pos.y = height - self.radius
        elif self.pos.y - self.radius < 0:
            self.pos.y = self.radius

pygame.init()

width = 800
height = 600

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("BALLS")
clock = pygame.time.Clock()

running = True
dt = 0

ball = Ball2D(1, 30, pygame.Vector2(400, 0), pygame.Color("red"))
    

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill("black")
    ball.process(dt)
    pygame.display.flip()
    dt = clock.tick(60) / 1000
    
pygame.quit()