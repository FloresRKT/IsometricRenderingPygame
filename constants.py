import math
from classes import Point

WINDOW_SIZE = WIDTH, HEIGHT = 1280, 720
CENTER = (WIDTH/2, HEIGHT/2)
DEFAULTMAPSIZE = 300

top = Point(CENTER[0], 0)
a = (DEFAULTMAPSIZE*math.sin(math.radians(30)))/math.sin(math.radians(90))
b = (DEFAULTMAPSIZE*math.sin(math.radians(60)))/math.sin(math.radians(90))

right = Point(top.x + b, top.y + a)
left = Point(top.x - b, top.y + a)
bottom = Point(CENTER[0], top.y + a*2)

camera_height = CENTER[1]/2 + (bottom.y - top.y)/2

map_size = DEFAULTMAPSIZE

DEFAULTHEIGHTUNIT = 30

height = DEFAULTHEIGHTUNIT

scale = 1.0

tick = 1/120

mapgrid = [
    [5, 5, 1, 4, 1, 0],
    [4, 4, 3, 4, 1, 3],
    [0, 5, 4, 3, 0, 2],
    [3, 2, 4, 0, 1, 0],
    [5, 0, 2, 4, 3, 5],
    [5, 3, 2, 2, 1, 3]
]

num_of_row = len(mapgrid)
num_of_col = len(mapgrid[0])

"""
mapgrid = [
    [6,5,4,3],
    [5,4,3,2],
    [4,3,2,1],
    [3,2,1,0]
]
"""

grid_vert = []