import math, sys, time
import pygame as pg
import constants as c
from classes import Point, Line


display = pg.display.set_mode(c.WINDOW_SIZE)
frame = pg.Surface(c.WINDOW_SIZE)

white = pg.Color(255,255,255,255)
gray50 = pg.Color(127,127,127,255)
gray25 = pg.Color(192,192,192,255)
black = pg.Color(0,0,0,255)
red = pg.Color(255,0,0,255)
green = pg.Color(0,255,0,255)
blue = pg.Color(0,0,255,255)
yellow = pg.Color(255,255,0,255)
magenta = pg.Color(255,0,255,255)

tick = 1/120

num_of_row = len(c.mapgrid)
num_of_col = len(c.mapgrid[0])

def update_map(size):
    c.top = Point(c.CENTER[0], 0)
    c.a = (size*math.sin(math.radians(30)))/math.sin(math.radians(90))
    c.b = (size*math.sin(math.radians(60)))/math.sin(math.radians(90))

    c.right = Point(c.top.x + c.b, c.top.y + c.a)
    c.left = Point(c.top.x - c.b, c.top.y + c.a)
    c.bottom = Point(c.CENTER[0], c.top.y + c.a*2)

    update_grid_vertices(size)

# line AB
# line CD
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

def update_grid_vertices(map_size):
    c.grid_vert = []
    for y in range(num_of_row):
        c.grid_vert.append([])

        for x in range(num_of_col):
            row_line = Line(
                Point(c.top.x - map_size/num_of_row*y * math.cos(math.radians(30)), 
                      c.top.y + map_size/num_of_row*y * math.sin(math.radians(30))), 
                Point(c.top.x + map_size/num_of_row*(num_of_row-y) * math.cos(math.radians(30)),
                      c.top.y + c.a + map_size/num_of_row*y * math.sin(math.radians(30)))
            )
            
            col_line = Line(
                Point(c.top.x + map_size/num_of_col*x * math.cos(math.radians(30)), 
                 c.top.y + map_size/num_of_col*x * math.sin(math.radians(30))), 
                Point(c.top.x - map_size/num_of_col*(num_of_col-x) * math.cos(math.radians(30)),
                      c.top.y + c.a + map_size/num_of_col*x * math.sin(math.radians(30)))
            )

            topleft_vert = solveIntersection(row_line.start, row_line.end, col_line.start, col_line.end)
            
            # old_topleft_vert = Point(map_size/num_of_col*x*math.cos(math.radians(30)), map_size/num_of_col*x*math.sin(math.radians(30)))
        
            tempx = map_size/num_of_col*(x+1)*math.cos(math.radians(30))
            topright_vert = Point(tempx, 
                tempx*math.sin(math.radians(30))/math.sin(math.radians(60)))
            
            # 
            bottomright_vert = Point(topleft_vert.x, topleft_vert.y + (topright_vert.y - topleft_vert.y)*2)

            # 
            bottomleft_vert = Point(topleft_vert.x - tempx, topleft_vert.y + (topright_vert.y - topleft_vert.y))

            """ topleft_vert = Point(0 - map_size/num_of_row*i * math.cos(math.radians(30)),
                0 - map_size/num_of_col*j * math.sin(math.radians(30)))
            
            #
            topright_vert = Point(topleft_vert.x + map_size/num_of_col*(j+1) * math.cos(math.radians(30)), 
                topleft_vert.y + map_size/num_of_col*(j+1) * math.sin(math.radians(30)))
            
            # 
            bottomright_vert = Point(topleft_vert.x, topleft_vert.y + (topright_vert.y - topleft_vert.y)*2)

            # 
            bottomleft_vert = Point(topleft_vert.x - (topright_vert.x - topleft_vert.x), topleft_vert.y + (bottomright_vert.y - topleft_vert.y)/2) """

            c.grid_vert[y].append([
                topleft_vert,
                topright_vert,
                bottomright_vert,
                bottomleft_vert
                ])
            
    debug_grid_vertices()

def render_map(map_size, camera_height):

    cell_width = math.sqrt(
        math.pow(c.top.x + map_size/num_of_row * math.cos(math.radians(30)) - c.top.x + map_size/(num_of_row+1) * math.cos(math.radians(30)), 2) +
        math.pow(c.top.y + map_size/num_of_row * math.sin(math.radians(30)) - c.top.y + map_size/(num_of_row+1) * math.sin(math.radians(30)), 2)
    )                      
 
    pg.draw.line(frame, white, (c.top.x, c.top.y + camera_height), (c.left.x, c.left.y + camera_height))
    pg.draw.line(frame, white, (c.left.x, c.left.y + camera_height), (c.bottom.x, c.bottom.y + camera_height))
    pg.draw.line(frame, white, (c.bottom.x, c.bottom.y + camera_height), (c.right.x, c.right.y + camera_height))
    pg.draw.line(frame, white, (c.right.x, c.right.y + camera_height), (c.top.x, c.top.y + camera_height))

    """ for y in range(num_of_row):
        pg.draw.line(frame, yellow, 
                     (c.top.x - map_size/num_of_row*y * math.cos(math.radians(30)), 
                      c.top.y + map_size/num_of_row*y * math.sin(math.radians(30)) + camera_height), 
                     (c.top.x + map_size/num_of_row*(num_of_row-y) * math.cos(math.radians(30)),
                      c.top.y + c.a + map_size/num_of_row*y * math.sin(math.radians(30)) + camera_height)
        ) """

    """ for x in range(num_of_col):
        pg.draw.line(frame, red, 
                     (c.top.x + map_size/num_of_col*x * math.cos(math.radians(30)), 
                      c.top.y + map_size/num_of_col*x * math.sin(math.radians(30)) + camera_height), 
                     (c.top.x - map_size/num_of_col*(num_of_col-x) * math.cos(math.radians(30)),
                      c.top.y + c.a + map_size/num_of_col*x * math.sin(math.radians(30)) + camera_height)
        ) """

    for y in range(len(c.grid_vert)):
        for x in range(len(c.grid_vert[0])):
            # Assigned values to variables for conciseness
            topleft = Point(c.top.x + c.grid_vert[y][x][0].x, c.grid_vert[y][x][0].y + camera_height)
            topright = Point(c.top.x + c.grid_vert[y][x][1].x, c.grid_vert[y][x][1].y + camera_height)
            bottomright = Point(c.top.x + c.grid_vert[y][x][2].x, c.grid_vert[y][x][2].y + camera_height)
            bottomleft = Point(c.top.x + c.grid_vert[y][x][3].x, c.grid_vert[y][x][3].y + camera_height)

            if c.mapgrid[y][x] > 0:
                pg.draw.polygon(frame, gray50, [
                    (topright.x, topright.y + camera_height),
                    (topright.x, topright.y - c.mapgrid[y][x] * 25 + camera_height),
                    (bottomright.x, bottomright.y - c.mapgrid[y][x] * 25 + camera_height),
                    (bottomright.x, bottomright.y + camera_height)
                ])

                pg.draw.polygon(frame, gray25, [
                    (bottomright.x, bottomright.y + camera_height),
                    (bottomright.x, bottomright.y - c.mapgrid[y][x] * 25 + camera_height),
                    (bottomleft.x, bottomleft.y - c.mapgrid[y][x] * 25 + camera_height),
                    (bottomleft.x, bottomleft.y + camera_height)
                ])
            
            """ pg.draw.polygon(frame, white, [
                    (topleft.x, topleft.y),
                    (topright.x, topright.y),
                    (bottomright.x, bottomright.y),
                    (bottomleft.x, bottomleft.y)
            ]) """

            pg.draw.line(frame, green, (topleft.x, topleft.y), (topright.x, topright.y))                # TOP SIDE
            pg.draw.line(frame, red, (topleft.x, topleft.y), (bottomleft.x, bottomleft.y))              # LEFT SIDE
            pg.draw.line(frame, magenta, (topright.x, topright.y), (bottomright.x, bottomright.y))      # RIGHT SIDE
            pg.draw.line(frame, yellow, (bottomright.x, bottomright.y), (bottomleft.x, bottomleft.y))   # BOTTOM SIDE
            pg.draw.rect(frame, white, (topleft.x, topleft.y, 10, 10))

def debug_grid_vertices():
    print(len(c.grid_vert))
    for y in range(len(c.grid_vert)):
        print('ROW', y)
        for x in range(len(c.grid_vert[0])):
            for i in range(4):
                print(c.grid_vert[y][x][i].x, c.grid_vert[y][x][i].y)
            print()

def main():
    pg.init()

    font = pg.font.Font(pg.font.get_default_font(), 32)

    CAMERAHEIGHT = c.CENTER[1]/2 + (c.bottom.y - c.top.y)/2

    map_size = c.DEFAULTMAPSIZE

    scrollable_height = range(int(c.CENTER[1]/2 - (c.bottom.y - c.top.y)/2), int(c.CENTER[1]/2 + c.bottom.y - c.top.y))

    update_map(map_size)

    
    
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: sys.exit()

        text = font.render('Camera height: ' + str(CAMERAHEIGHT), True, white, black)

        display.fill(black)
        frame.fill(black)

        frame.blit(text, pg.Rect(0, 0, 500, 100))

        for y in range(num_of_row):
            for x in range(num_of_col):
                row_line = Line(
                    Point(c.top.x - map_size/num_of_row*y * math.cos(math.radians(30)), 
                            c.top.y + map_size/num_of_row*y * math.sin(math.radians(30))), 
                    Point(c.top.x + map_size/num_of_row*(num_of_row-y) * math.cos(math.radians(30)),
                            c.top.y + c.a + map_size/num_of_row*y * math.sin(math.radians(30)))
                )
                
                col_line = Line(
                    Point(c.top.x + map_size/num_of_col*x * math.cos(math.radians(30)), 
                        c.top.y + map_size/num_of_col*x * math.sin(math.radians(30))), 
                    Point(c.top.x - map_size/num_of_col*(num_of_col-x) * math.cos(math.radians(30)),
                            c.top.y + c.a + map_size/num_of_col*x * math.sin(math.radians(30)))
                )

                intersection = solveIntersection(row_line.start, row_line.end, col_line.start, col_line.end)
                print(intersection.x - c.CENTER[0], intersection.y)

                pg.draw.line(frame, red, (row_line.start.x, row_line.start.y), (row_line.end.x, row_line.end.y))
                pg.draw.line(frame, white, (col_line.start.x, col_line.start.y), (col_line.end.x, col_line.end.y))

        display.blit(frame, (0, 0))

        pg.display.flip()

        time.sleep(tick)

main()
