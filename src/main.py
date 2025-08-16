import pygame

gravity: pygame.Vector2 = pygame.Vector2(0, 100)

class Ball2D:
    def __init__(self, pos: pygame.Vector2 = pygame.Vector2(0, 0), radius = 1.0, color: pygame.Color = "red"):
        self.pos = pos
        self.radius = radius
        self.color = color
        self.velocity: pygame.Vector2 = pygame.Vector2(0, 0)
    
    def process(self, delta_time):
        pygame.draw.circle(screen, self.color, self.pos, self.radius)
        
        apply_gravity(self)
        rebound(self)
        self.pos += self.velocity * delta_time
        

def rebound(obj: Ball2D):
    if obj.pos.x + obj.radius > width or obj.pos.x - obj.radius < 0:
        obj.velocity.x = -obj.velocity.x * 0.5
        
    if obj.pos.y + obj.radius > height - height_padding or obj.pos.y - obj.radius < 0:
        obj.velocity.y = -obj.velocity.y * 0.5
        
    if abs(obj.velocity.x) < min_speed: obj.velocity.x = 0
    if abs(obj.velocity.y) < min_speed: obj.velocity.y = 0
def apply_gravity(obj: Ball2D):
    if obj.pos.y + obj.radius < height - height_padding:
        obj.velocity.y += gravity.y
    obj.pos.y = min(obj.pos.y, height - height_padding)
           
    

pygame.init()

width = 800
height = 600
height_padding = 5
min_speed = 10

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("BALLS")
clock = pygame.time.Clock()

running = True
dt = 0

ball: Ball2D = Ball2D(pygame.Vector2(width / 2, 10), 10)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill("white")
    ball.process(dt)
    pygame.display.update()
    dt = clock.tick(60) / 1000
    
pygame.quit()