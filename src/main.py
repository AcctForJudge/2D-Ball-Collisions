import pygame
from random import randrange

gravity_y = 9.8
bounce_stop = 0.3 # stop bouncing after colliding

class Ball2D:
    def __init__(self, mass: float, radius: float, pos: pygame.Vector2, color: pygame.Color, bounce: float = 1):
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
                    
        if self.pos.x >= width - self.radius or self.pos.x <= self.radius:
            self.velocity.x *= -self.bounce
            
        # move position
        self.pos += self.velocity * delta_time
        
        # clamp to stay withing bounds
        if self.pos.x + self.radius > width:
            self.pos.x = width - self.radius
        elif self.pos.x - self.radius < 0:
            self.pos.x = self.radius
        if self.pos.y + self.radius > height:
            self.pos.y = height - self.radius
        # elif self.pos.y - self.radius < 0:
        #     self.pos.y = self.radius
            
# helpers
def distance_bet(ball1: Ball2D, ball2: Ball2D):
    return pow( pow(ball1.pos.x - ball2.pos.x, 2) + pow(ball1.pos.y - ball2.pos.y, 2), 0.5)

def are_colliding(ball1: Ball2D, ball2: Ball2D):
    return distance_bet(ball1, ball2) < ball1.radius + ball2.radius

def collide(ball1: Ball2D, ball2: Ball2D):
    #from the coding train
    mSum = ball1.mass + ball2.mass
    impact_line: pygame.Vector2 = ball2.pos - ball1.pos
    velocity_diff = ball2.velocity - ball1.velocity
    
    d = distance_bet(ball1, ball2)
    overlap= d - (ball1.radius + ball2.radius)
    direction = overlap * 0.5 * impact_line.normalize()
    ball1.pos += direction
    ball2.pos -= direction
    num = (2 * velocity_diff * impact_line * impact_line) 
    
    den = (mSum * d ** 2) 
    ball1.velocity += ball1.mass * num / den
    ball2.velocity += -ball2.mass * num / den

pygame.init()

width = 800
height = 600

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("BALLS")
clock = pygame.time.Clock()

running = True
dt = 0

ball1 = Ball2D(1, 50, pygame.Vector2(200, 0), pygame.Color("red"))
ball2 = Ball2D(1, 50, pygame.Vector2(600, 0), pygame.Color("blue"))
    
# balls = [ball1, ball2]
ball1.velocity.x = 200
ball2.velocity.x = -200

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill("black")
    ball1.process(dt)
    ball2.process(dt)
    # for ball in balls:
    #     for other_ball in balls:
    #         if other_ball is not ball:
    if are_colliding(ball1, ball2):
        collide(ball1, ball2)
    pygame.display.flip()
    dt = clock.tick(60) / 1000
    # print(distance_bet(ball1, ball2))
    # print(0.5 * (ball1.mass * ball1.velocity.magnitude() ** 2 + ball2.mass * ball2.velocity.magnitude() ** 2))
    # print(ball1.velocity)
pygame.quit()