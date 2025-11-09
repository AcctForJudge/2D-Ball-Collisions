import pygame
from random import randrange

gravity_y = 4#4
bounce_stop = 0.3 # stop bouncing after colliding
num_balls = 30
# classes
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

class Rectangle:
    # center, total width and height
    def __init__(self, pos_x, pos_y, width, height):
        self.x = pos_x
        self.y = pos_y
        self.width = width
        self.height = height
        
        self.left = pos_x - width / 2
        self.right = pos_x + width / 2
        self.top = pos_y - height / 2
        self.bottom = pos_y + height / 2
        
    def contains(self, ball: Ball2D):
        return self.left <= ball.pos.x and self.right >= ball.pos.x \
            and self.top <= ball.pos.y and self.bottom >= ball.pos.y
    
    def intersects(self, other):
        return (self.left < other.left or other.right < self.left or self.bottom < other.top or other.bottom < self.top)

class Quadtree:
    def __init__(self, boundary: Rectangle, capacity = 4):
        self.boundary = boundary
        self.capacity = capacity
        self.points = []
        self.divided = False
        self.ne = self.nw = self.sw = self.se = None
        
    def insert(self, ball: Ball2D):
        if not self.boundary.contains(ball):
            return False
         
        if len(self.points) < self.capacity and self.nw == None:
            self.points.append(ball)
            return True
        if self.nw == None:
            self.subdivide()
        if self.nw.insert(ball): return True
        if self.ne.insert(ball): return True
        if self.sw.insert(ball): return True
        if self.se.insert(ball): return True
        return False
                
    def subdivide(self):
        
        bx = self.boundary.x
        by = self.boundary.y
        bw = self.boundary.width
        bh = self.boundary.height
        
        nwb = Rectangle(bx - bw / 4, by - bh / 4, bw / 2, bh / 2)
        self.nw = Quadtree(nwb, self.capacity)
        neb = Rectangle(bx + bw / 4, by - bh / 4, bw / 2, bh / 2)
        self.ne = Quadtree(neb, self.capacity)
        swb = Rectangle(bx - bw / 4, by + bh / 4, bw / 2, bh / 2)
        self.sw = Quadtree(swb, self.capacity)
        seb = Rectangle(bx + bw / 4, by + bh / 4, bw / 2, bh / 2)
        self.se = Quadtree(seb, self.capacity)
        
        self.divided = True
    
    def query_range(self, range_: Rectangle):
        points_in_range = []
        
        if not self.boundary.intersects(range_):
            return points_in_range
        
        for p in self.points:
            if range_.contains(p):
                points_in_range.append(p)
        
        if not self.divided:
            return points_in_range
        
        points_in_range += self.nw.query_range(range_)
        points_in_range += self.ne.query_range(range_)
        points_in_range += self.sw.query_range(range_)
        points_in_range += self.se.query_range(range_)

        return points_in_range
        
    def draw(self):
        pygame.draw.rect(screen, pygame.Color("white"), pygame.Rect(self.boundary.x - self.boundary.width / 2, self.boundary.y - self.boundary.height / 2, self.boundary.width, self.boundary.height), 1)
        if self.divided:
            self.nw.draw()
            self.ne.draw()
            self.sw.draw()
            self.se.draw()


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
for i in range(num_balls):
    radius = randrange(5, 15)
    ball = Ball2D( radius ** 2, radius , pygame.Vector2(randrange(radius, width), randrange(radius, height - 300)), 
                pygame.Color(randrange(100, 255), randrange(100, 255), randrange(100, 255), 1), 1)
    balls.append(ball)

cont = "y"
while running:
    screen.fill("black")
    # qt = Quadtree(Rectangle(width / 2, height / 2, width, height), 4)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        # elif event.type == pygame.MOUSEBUTTONDOWN:
        #     mouse_pos = pygame.mouse.get_pos()
        #     ball = Ball2D(1, 10, pygame.Vector2(mouse_pos[0], mouse_pos[1]), pygame.Color("white"))
        #     balls.append(ball)
            # print(len(qt.points))

    # for ball in balls:
    #     qt.insert(ball)
    #     pygame.draw.circle(screen, ball.color, ball.pos, ball.radius)
    # ball1.process(dt)
    # ball2.process(dt)
    # for ball in balls:
    #     for other_ball in balls:
    #         if other_ball is not ball:
    # if are_colliding(ball1, ball2):
    #     collide(ball1, ball2)
    rectang = Rectangle(width / 2, 300, 400, 400)
    for ball in balls:
        ball.process(dt)
        # qt.insert(ball)
        for other_ball in balls:
            if other_ball != ball:
                if are_colliding(ball, other_ball):
                    collide(ball, other_ball)
    # qt.draw()   
    
    # points = qt.query_range(rectang)
    # print(len(points))
    # for point in points:
        # b = Ball2D(point.mass, point.radius + 1, point.pos, pygame.Color("white"), point.bounce)
        # b.process(dt)
    
    # if points != []:
    #     while True:
    #         cont = input("continue?: ")
    #         if cont == "y":
    #             break
        
    # pygame.draw.rect(screen, pygame.Color("red"), pygame.Rect(rectang.x - rectang.width / 2, rectang.y - rectang.height / 2, rectang.width, rectang.height), 1)
    pygame.display.flip()
    dt = clock.tick(60) / 1000
    # print(balls[0].pos)
    # print(distance_bet(ball1, ball2))
    # print(0.5 * (ball1.mass * ball1.velocity.magnitude() ** 2 + ball2.mass * ball2.velocity.magnitude() ** 2))
    # print(ball1.velocity)
    # print(f"frame time: {dt}, fps: {1 / dt}")
pygame.quit()