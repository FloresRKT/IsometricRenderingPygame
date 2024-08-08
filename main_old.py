import sys, math, time
import pygame as pg
import numpy as np
from scipy.linalg import lu

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    # Get magnitude using distance formula
    def get_magnitude(self, origin):
        return math.sqrt(math.pow(self.x-origin.x, 2) + math.pow(self.y-origin.y, 2))

    # Normalize vector
    def normalize(self, origin):
        mag = self.get_magnitude(origin)

        self.x = self.x / mag
        self.y = self.y / mag

    # Get angle of vector in degrees
    def get_angle(self):
        return math.degrees(math.atan2(self.y, self.x))


size = width, height = 960, 540
center_coord = width/2, height/2

bounds = pg.Rect(center_coord[0]-430, center_coord[1]-220, 860, 440)

"""
Matrix of each side of game bounds
############################################
"""
l_bound = np.array([
    Point(center_coord[0]-430, center_coord[0]-430), # Top left
    Point(center_coord[0]-430, center_coord[0]+10)  # Bottom left
])
r_bound = np.array([
    Point(center_coord[0]+430, center_coord[0]-430), # Top right
    Point(center_coord[0]+430, center_coord[0]+10)   # Bottom right
])
top_bound = np.array([
    Point(center_coord[0]-430, center_coord[0]-430), # Top left
    Point(center_coord[0]+430, center_coord[0]-430)  # Top right
])
bot_bound = np.array([
    Point(center_coord[0]-430, center_coord[0]+10),  # Bottom left
    Point(center_coord[0]+430, center_coord[0]+10)   # Bottom right
])

"""
Color constants
############################################
"""
black = pg.Color(0, 0, 0, 255)
white = pg.Color(255, 255, 255, 255)
white50 = pg.Color(255, 255, 255, 127)
red = pg.Color(255, 0, 0, 255)
blue = pg.Color(0, 0, 255, 127)
yellow = pg.Color(255, 255, 0, 255)

tick = 0.01

ray_length = 1000
speed = [2, 2]

screen = pg.display.set_mode(size)

# Check for intersecting lines by solving system of linear equations on two 2x2 matrices
def solve_sle(matrix1, matrix2):
    pass


# Massive TODO
# line AB is vector from origin
# line CD line segment
def solveIntersection(a, b, c, d):
    denominator = ((b.x - a.x) * (d.y - c.y)) - ((b.y - a.y) * (d.x - c.x))
    numerator1 = ((a.y - c.y) * (d.x - c.x)) - ((a.x - c.x) * (d.y - c.y))
    numerator2 = ((a.y - c.y) * (b.x - a.x)) - ((a.x - c.x) * (b.y - a.y))

    # Detect coincident lines
    if (denominator == 0): 
        return None
    
    r = numerator1 / denominator
    s = numerator2 / denominator

    if (r >= 0 and r <= 1) and (s >= 0 and s <= 1):
        return Point(a.x + r*(b.x - a.x), a.y + r*(b.y - a.y))


def get_dist(p1, p2):
    return math.sqrt(math.pow(p2.x-p1.x, 2) + math.pow(p2.y-p1.y, 2))

class Environment:
    def __init__(self, x, y, size):
        self.x = x
        self.y = y
        self.size = size
        self.rect = pg.Rect(self.x, self.y, self.size, self.size)

class Player:
    def __init__(self):
        self.x = center_coord[0]
        self.y = center_coord[1]
        self.v = Vector(0, -1)
        self.angle = 0
        self.fov = 90                           # FOV in degrees
        self.l_fov = Vector(0,0)                # Leftside FOV
        self.r_fov = Vector(0,0)                # Rightside FOV
        self.turn_spd = 1
        self.move_spd = 5
        self.size = 5                           # Size of object, used in rendering and collisions
        self.rect = pg.Rect(self.x, self.y, self.size, self.size)

        self.update_fov()

    def update_fov(self):
        self.angle = self.v.get_angle()

        l_fov_angle = math.radians(self.angle + self.fov/2)
        r_fov_angle = math.radians(self.angle - self.fov/2)

        self.l_fov.x = math.cos(l_fov_angle)
        self.l_fov.y = math.sin(l_fov_angle)

        self.r_fov.x = math.cos(r_fov_angle)
        self.r_fov.y = math.sin(r_fov_angle)

        # DEBUGGING: angles
        # print(str(int(self.l_fov.get_angle())) + "\t" + str(int(self.angle)) + "\t" + str(int(self.r_fov.get_angle())))

    def update_vector(self):
        self.v.x = math.cos(math.radians(self.angle))
        self.v.y = math.sin(math.radians(self.angle))

    def get_coord(self):
        return Point(self.x, self.y)

    # Check line of sight on objects. TODO
    def check_lof(self):
        slices = 20
        for i in range(slices):
            pg.draw.line(screen, yellow, (self.x, self.y), 
                            (  
                                self.x + math.cos(math.radians(self.l_fov.get_angle() * i*(1/slices))) * ray_length, 
                                self.y - math.sin(math.radians(self.l_fov.get_angle() * i*(1/slices))) * ray_length
                            )
                        )
    
    def draw_lof(self, origin):
        l_fov_point = Point(self.x + math.cos(math.radians(self.l_fov.get_angle())) * ray_length, self.y - math.sin(math.radians(self.l_fov.get_angle())) * ray_length)
        r_fov_point = Point(self.x + math.cos(math.radians(self.r_fov.get_angle())) * ray_length, self.y - math.sin(math.radians(self.r_fov.get_angle())) * ray_length)

        def solve_left():
            l_fov = solveIntersection(l_fov_point, origin, l_bound[0], l_bound[1])
            if (l_fov != None): return l_fov
            l_fov = solveIntersection(l_fov_point, origin, r_bound[0], r_bound[1])
            if (l_fov != None): return l_fov
            l_fov = solveIntersection(l_fov_point, origin, top_bound[0], top_bound[1])
            if (l_fov != None): return l_fov
            l_fov = solveIntersection(l_fov_point, origin, bot_bound[0], bot_bound[1])
            if (l_fov != None): return l_fov

        def solve_right():
            r_fov = solveIntersection(r_fov_point, origin, l_bound[0], l_bound[1])
            if (r_fov != None): return r_fov
            r_fov = solveIntersection(r_fov_point, origin, r_bound[0], r_bound[1])
            if (r_fov != None): return r_fov
            r_fov = solveIntersection(r_fov_point, origin, top_bound[0], top_bound[1])
            if (r_fov != None): return r_fov
            r_fov = solveIntersection(r_fov_point, origin, bot_bound[0], bot_bound[1])
            if (r_fov != None): return r_fov

        def find_corners():
            corners = []
            p1 = Vector(self.x + l_bound[0].x, self.y - l_bound[0].y)
            p2 = Vector(self.x + r_bound[0].x, self.y - r_bound[0].y)
            p3 = Vector(self.x + r_bound[1].x, self.y - r_bound[1].y)
            p4 = Vector(self.x + l_bound[1].x, self.y - l_bound[1].y)

            p1.normalize(self.get_coord())
            """
            p2.normalize(self.get_coord())
            p3.normalize(self.get_coord())
            p4.normalize(self.get_coord()) 
"""

            print(p1.x, p1.y, p1.get_angle())
            #print(p1.get_angle(), p2.get_angle(), p3.get_angle(), p4.get_angle())

            l_fov_angle = self.l_fov.get_angle()
            r_fov_angle = self.r_fov.get_angle()
            if (p1.get_angle() >= l_fov_angle and p1.get_angle() <= r_fov_angle): corners.append(p1)
            if (p2.get_angle() >= l_fov_angle and p2.get_angle() <= r_fov_angle): corners.append(p2)
            if (p3.get_angle() >= l_fov_angle and p3.get_angle() <= r_fov_angle): corners.append(p3)
            if (p4.get_angle() >= l_fov_angle and p4.get_angle() <= r_fov_angle): corners.append(p4)

            return corners
            

        l_point = solve_left()
        r_point = solve_right()
        corner_point = find_corners()

        if len(corner_point) > 1:
            pg.draw.polygon(screen, yellow, [
                (self.x, self.y), 
                (l_point.x, l_point.y), 
                (corner_point[0].x, corner_point[0].y),
                (corner_point[1].x, corner_point[1].y), 
                (r_point.x, r_point.y)
                ])
        elif len(corner_point) == 1:
            pg.draw.polygon(screen, yellow, [
                (self.x, self.y), 
                (l_point.x, l_point.y), 
                (corner_point[0].x, corner_point[0].y), 
                (r_point.x, r_point.y)
                ])
        else:
            pg.draw.polygon(screen, yellow, [
                (self.x, self.y), 
                (l_point.x, l_point.y), 
                (r_point.x, r_point.y)
                ])
            
            
        # Front facing vector
        pg.draw.line(screen, red, (self.x, self.y), 
                     (self.x + math.cos(math.radians(self.angle)) * ray_length, 
                      self.y - math.sin(math.radians(self.angle)) * ray_length), 4)
        
        # Left side fov vector
        pg.draw.line(screen, red, (self.x, self.y), 
                     (l_point.x, l_point.y), 2)
        
        # Right side fov vector
        pg.draw.line(screen, red, (self.x, self.y), 
                     (r_point.x, r_point.y), 2)


# Check if player is inside bounds
def check_for_bounds(p):
    print(p.y - p.size >= bounds[1])
    if (p.x - p.size >= bounds[0] and p.x + p.size*2 <= bounds[0]+bounds[2] and p.y - p.size >= bounds[1] and p.y + p.size*2 <= bounds[1]+bounds[3]):
        return True
    else:
        print("x: ", p.x, "y: ", p.y, "\tout of bounds")
        return False

def main():
    pg.init()

    p = Player()

    env1 = Environment(200, 200, 30)

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: sys.exit()

        keys = pg.key.get_pressed()
        if keys[pg.K_UP]:
            if check_for_bounds(p):
                p.x += math.cos(math.radians(p.angle)) * p.move_spd
                p.y -= math.sin(math.radians(p.angle)) * p.move_spd
                p.update_fov()
        if keys[pg.K_DOWN]:
            if check_for_bounds(p):
                p.x -= math.cos(math.radians(p.angle)) * p.move_spd
                p.y += math.sin(math.radians(p.angle)) * p.move_spd
                p.update_fov()
        if keys[pg.K_LEFT]:
            p.angle += p.turn_spd
            p.update_vector()
            p.update_fov()
        if keys[pg.K_RIGHT]:
            p.angle -= p.turn_spd
            p.update_vector()
            p.update_fov()

        screen.fill(black)

        pg.draw.rect(screen, white, bounds, 1)

        pg.draw.arc(screen, white, [p.x - ray_length, p.y - ray_length, ray_length*2, ray_length*2], 
                    math.radians(p.angle - (p.fov/2)), 
                    math.radians(p.angle + (p.fov/2)))
        
        p.draw_lof(Point(p.x, p.y))
        
        pg.draw.rect(screen, white, env1.rect)

        pg.draw.circle(screen, white, (p.x, p.y), p.size)

        pg.display.flip()

        time.sleep(tick)

    return 0

if __name__ == '__main__':
    main()