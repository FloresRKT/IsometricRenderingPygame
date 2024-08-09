import math, random, sys, time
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

def update_map():
    c.top = Point(c.CENTER[0], 0)
    c.a = (c.map_size*math.sin(math.radians(30)))/math.sin(math.radians(90))
    c.b = (c.map_size*math.sin(math.radians(60)))/math.sin(math.radians(90))

    c.right = Point(c.top.x + c.b, c.top.y + c.a)
    c.left = Point(c.top.x - c.b, c.top.y + c.a)
    c.bottom = Point(c.CENTER[0], c.top.y + c.a*2)

    update_grid_vertices()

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

def update_grid_vertices():
    c.grid_vert = []
    for y in range(c.num_of_row):
        c.grid_vert.append([])

        for x in range(c.num_of_col):
            row_line = Line(
                Point(c.top.x - 0.1 - c.map_size/c.num_of_row*y * math.cos(math.radians(30)), 
                      c.top.y - 0.1 + c.map_size/c.num_of_row*y * math.sin(math.radians(30))), 
                Point(c.top.x + 0.1 + c.map_size/c.num_of_row*(c.num_of_row-y) * math.cos(math.radians(30)),
                      c.top.y + 0.1 + c.a + c.map_size/c.num_of_row*y * math.sin(math.radians(30)))
            )
            
            col_line = Line(
                Point(c.top.x + 0.1 + c.map_size/c.num_of_col*x * math.cos(math.radians(30)), 
                      c.top.y - 0.1 + c.map_size/c.num_of_col*x * math.sin(math.radians(30))), 
                Point(c.top.x - 0.1 - c.map_size/c.num_of_col*(c.num_of_col-x) * math.cos(math.radians(30)),
                      c.top.y + 0.1 + c.a + c.map_size/c.num_of_col*x * math.sin(math.radians(30)))
            )

            topleft_vert = solveIntersection(row_line.start, row_line.end, col_line.start, col_line.end)
            topleft_vert.x -= c.CENTER[0] 

            tempx = c.map_size/c.num_of_col*math.cos(math.radians(30))

            topright_vert = Point(topleft_vert.x + tempx, topleft_vert.y + tempx*math.sin(math.radians(30))/math.sin(math.radians(60)))
            
            # 
            bottomright_vert = Point(topleft_vert.x, topleft_vert.y + (topright_vert.y - topleft_vert.y)*2)

            # 
            bottomleft_vert = Point(topleft_vert.x - tempx, topleft_vert.y + (topright_vert.y - topleft_vert.y))

            c.grid_vert[y].append([
                topleft_vert,
                topright_vert,
                bottomright_vert,
                bottomleft_vert
                ])

def render_map():

    # Unused variable
    cell_width = math.sqrt(
        math.pow(c.top.x + c.map_size/c.num_of_row * math.cos(math.radians(30)) - c.top.x + c.map_size/(c.num_of_row+1) * math.cos(math.radians(30)), 2) +
        math.pow(c.top.y + c.map_size/c.num_of_row * math.sin(math.radians(30)) - c.top.y + c.map_size/(c.num_of_row+1) * math.sin(math.radians(30)), 2)
    )                      
 
    # Draw map borders. Used as a guide
    pg.draw.line(frame, white, (c.top.x, c.top.y + c.camera_height), (c.left.x, c.left.y + c.camera_height))
    pg.draw.line(frame, white, (c.left.x, c.left.y + c.camera_height), (c.bottom.x, c.bottom.y + c.camera_height))
    pg.draw.line(frame, white, (c.bottom.x, c.bottom.y + c.camera_height), (c.right.x, c.right.y + c.camera_height))
    pg.draw.line(frame, white, (c.right.x, c.right.y + c.camera_height), (c.top.x, c.top.y + c.camera_height))

    # Draw row gridlines. Used as a guide
    for y in range(c.num_of_row):
        pg.draw.line(frame, yellow, 
                     (c.top.x - c.map_size/c.num_of_row*y * math.cos(math.radians(30)), 
                      c.top.y + c.map_size/c.num_of_row*y * math.sin(math.radians(30)) + c.camera_height), 
                     (c.top.x + c.map_size/c.num_of_row*(c.num_of_row-y) * math.cos(math.radians(30)),
                      c.top.y + c.a + c.map_size/c.num_of_row*y * math.sin(math.radians(30)) + c.camera_height)
        )

    # Draw column gridlines. Used as a guide
    for x in range(c.num_of_col):
        pg.draw.line(frame, red, 
                     (c.top.x + c.map_size/c.num_of_col*x * math.cos(math.radians(30)), 
                      c.top.y + c.map_size/c.num_of_col*x * math.sin(math.radians(30)) + c.camera_height), 
                     (c.top.x - c.map_size/c.num_of_col*(c.num_of_col-x) * math.cos(math.radians(30)),
                      c.top.y + c.a + c.map_size/c.num_of_col*x * math.sin(math.radians(30)) + c.camera_height)
        )

    for y in range(c.num_of_row):
        for x in range(c.num_of_col):
            render_right_face = False
            render_bottom_face = False
            render_top_face = False

            # Assigned values to variables for conciseness
            topleft = Point(c.top.x + c.grid_vert[y][x][0].x, c.grid_vert[y][x][0].y + c.camera_height)
            topright = Point(c.top.x + c.grid_vert[y][x][1].x, c.grid_vert[y][x][1].y + c.camera_height)
            bottomright = Point(c.top.x + c.grid_vert[y][x][2].x, c.grid_vert[y][x][2].y + c.camera_height)
            bottomleft = Point(c.top.x + c.grid_vert[y][x][3].x, c.grid_vert[y][x][3].y + c.camera_height)

            try:
                if (c.mapgrid[y][x+1] < c.mapgrid[y][x]) and (c.mapgrid[y+1][x+1] - c.mapgrid[y][x] <= 5) and c.mapgrid[y][x] > 0:
                    render_right_face = True
            except IndexError:
                render_right_face = True

            try:
                if (c.mapgrid[y+1][x] < c.mapgrid[y][x]) and (c.mapgrid[y+1][x+1] - c.mapgrid[y][x] <= 5) and c.mapgrid[y][x] > 0:
                    render_bottom_face = True
            except IndexError:
                render_bottom_face = True

            try:
                if (c.mapgrid[y+1][x+1] - c.mapgrid[y][x] <= 5) and (c.mapgrid[y][x+1] - c.mapgrid[y][x] <= 5) and (c.mapgrid[y+1][x] - c.mapgrid[y][x] <= 5):
                    render_top_face = True
            except IndexError:
                render_top_face = True

            if render_right_face:
                pg.draw.polygon(frame, gray50, [
                    (topright.x, topright.y),
                    (topright.x, topright.y - c.mapgrid[y][x] * c.height),
                    (bottomright.x, bottomright.y - c.mapgrid[y][x] * c.height),
                    (bottomright.x, bottomright.y)
                ])
            
            if render_bottom_face:
                pg.draw.polygon(frame, gray25, [
                    (bottomright.x, bottomright.y),
                    (bottomright.x, bottomright.y - c.mapgrid[y][x] * c.height),
                    (bottomleft.x, bottomleft.y - c.mapgrid[y][x] * c.height),
                    (bottomleft.x, bottomleft.y)
                ])
            
            if render_top_face:
                pg.draw.polygon(frame, white, [
                    (topleft.x, topleft.y - c.mapgrid[y][x] * c.height),
                    (topright.x, topright.y - c.mapgrid[y][x] * c.height),
                    (bottomright.x, bottomright.y - c.mapgrid[y][x] * c.height),
                    (bottomleft.x, bottomleft.y - c.mapgrid[y][x] * c.height)
                ])

            # DEBUG LINES
            #pg.draw.line(frame, green, (topleft.x, topleft.y), (topright.x, topright.y))                # TOP SIDE
            #pg.draw.line(frame, red, (topleft.x, topleft.y), (bottomleft.x, bottomleft.y))              # LEFT SIDE
            #pg.draw.line(frame, magenta, (topright.x, topright.y), (bottomright.x, bottomright.y))      # RIGHT SIDE
            #pg.draw.line(frame, yellow, (bottomright.x, bottomright.y), (bottomleft.x, bottomleft.y))   # BOTTOM SIDE
            #pg.draw.rect(frame, white, (topleft.x, topleft.y, 10, 10))                                  # TOP LEFT VERTEX
            #pg.draw.rect(frame, yellow, (topright.x, topright.y, 10, 10))                                  # TOP RIGHT VERTEX

def debug_grid_vertices():
    rows = len(c.grid_vert)
    cols = len(c.grid_vert[0])
    print('Rows:', rows, 'Columns:', cols, 'Total :', rows*cols)
    for y in range(len(c.grid_vert)):
        print('ROW', y)
        for x in range(len(c.grid_vert[0])):
            for i in range(4):
                print(c.grid_vert[y][x][i].x, c.grid_vert[y][x][i].y)
            print()

def transpose(arr, clockwise=True):
    for y in range(len(arr)):
        for x in range(y, len(arr[y])):
            if x == y:
                continue
            else:
                temp = arr[y][x]
                arr[y][x] = arr[x][y]
                arr[x][y] = temp
                
    if clockwise:
        for y in range(len(arr)):
            for x in range(len(arr[0])//2):
                temp = arr[y][x]
                arr[y][x] = arr[y][len(arr[0])-1-x]
                arr[y][len(arr[0])-1-x] = temp
    else:
        for x in range(len(arr[0])):
            for y in range(len(arr)//2):
                temp = arr[y][x]
                arr[y][x] = arr[len(arr[0])-1-y][x]
                arr[len(arr[0])-1-y][x] = temp

def main():
    pg.init()

    font = pg.font.Font(pg.font.get_default_font(), 32)

    scrollable_height = range(int(c.CENTER[1]/2 - (c.bottom.y - c.top.y)/4), int(c.CENTER[1]/2 + c.bottom.y - c.top.y))

    update_map()

    prev_frame = time.time()

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: sys.exit()

            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:                       # Left click
                    transpose(c.mapgrid, False)
                    print('rotated counterclockwise')
                    update_map()
                elif event.button == 3:                     # Right click
                    transpose(c.mapgrid, True)
                    print('rotated clockwise')
                    update_map()
                elif event.button == 4:                     # Scroll up
                    if (c.scale + 0.1 <= 2.01):
                        c.scale = c.scale + 0.1
                        c.map_size = c.DEFAULTMAPSIZE * c.scale
                        c.height = c.DEFAULTHEIGHTUNIT * c.scale
                        update_map()
                elif event.button == 5:                     # Scroll down
                    if (c.scale - 0.1 >= 0.49):
                        c.scale = c.scale - 0.1
                        c.map_size = c.DEFAULTMAPSIZE * c.scale
                        c.height = c.DEFAULTHEIGHTUNIT * c.scale
                        update_map()

            if event.type == pg.KEYUP:
                if event.key == pg.K_SPACE:
                    c.mapgrid = []
                    size = random.randint(1, 50)
                    for y in range(size):
                        c.mapgrid.append([])
                        for x in range(size):
                            c.mapgrid[y].append(random.randint(0, 9))

                    print('Created new map of size {}'.format(size)) 
                    c.num_of_row = c.num_of_col = size

                    update_map() 

        keys = pg.key.get_pressed()
        if keys[pg.K_UP]:
            if c.camera_height + 10 <= scrollable_height.stop+1:
                c.camera_height += 10
                update_grid_vertices()
        if keys[pg.K_DOWN]:
            if c.camera_height - 10 >= scrollable_height.start:
                c.camera_height -= 10
                update_grid_vertices()
            

        text1 = font.render(str.format('Camera height: {}', c.camera_height), True, white, black)
        text2 = font.render(str.format('Zoom scale: {}x', round(c.scale, 2)), True, white, black)

        display.fill(black)
        frame.fill(black)

        render_map()

        frame.blit(text1, pg.Rect(0, 50, 500, 50))
        frame.blit(text2, pg.Rect(0, 100, 500, 50))

        current_frame = time.time()

        frame_rate_text = font.render('FPS: {}'.format(int(1000/((current_frame - prev_frame)*1000))), True, white, black)

        prev_frame = current_frame

        frame.blit(frame_rate_text, pg.Rect(0, 0, 500, 50))

        display.blit(frame, (0, 0))
        
        pg.display.flip()

        time.sleep(c.tick)

if __name__ == '__main__':
    main()
