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
        if self.pos.y <= self.radius:
            self.velocity.y *= -self.bounce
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

aspect_ratio = 16/9
height = 800
width = int(height * aspect_ratio)

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("BALLS")
clock = pygame.time.Clock()

running = True
dt = 0

# ball1 = Ball2D(1, 50, pygame.Vector2(200, 0), pygame.Color("red"))
# ball2 = Ball2D(1, 50, pygame.Vector2(600, 0), pygame.Color("blue"))
    
# # balls = [ball1, ball2]
# ball1.velocity.x = 200
# ball2.velocity.x = -200
balls = []
for i in range(100):
    radius = randrange(10, 20)
    ball = Ball2D( radius ** 2, radius , pygame.Vector2(randrange(radius, width), randrange(radius, height - 300)), 
                pygame.Color(randrange(100, 255), randrange(100, 255), randrange(100, 255), 1), 1)
    balls.append(ball)
    
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill("black")
    # ball1.process(dt)
    # ball2.process(dt)
    # for ball in balls:
    #     for other_ball in balls:
    #         if other_ball is not ball:
    # if are_colliding(ball1, ball2):
    #     collide(ball1, ball2)
    
    for ball in balls:
        ball.process(dt)
        for other_ball in balls:
            if other_ball != ball:
                if are_colliding(ball, other_ball):
                    collide(ball, other_ball)
    pygame.display.flip()
    dt = clock.tick(60) / 1000
    # print(balls[0].pos)
    # print(distance_bet(ball1, ball2))
    # print(0.5 * (ball1.mass * ball1.velocity.magnitude() ** 2 + ball2.mass * ball2.velocity.magnitude() ** 2))
    # print(ball1.velocity)
    print(f"frame time: {dt}, fps: {1 / dt}")
pygame.quit()