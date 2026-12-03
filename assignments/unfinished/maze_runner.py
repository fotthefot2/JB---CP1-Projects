# for general use homework

#judah beagley, period one, maze runner
import random
import turtle as mazer
mazer.hideturtle()
mazer.shape("square")
mazer.pensize(5)
mazer.penup()
mazer.goto(500,500)
mazer.pendown()
mazer.right(90)
mazer.forward(1000)
mazer.right(90)
mazer.forward(1000)
mazer.right(90)
mazer.forward(1000)
mazer.right(90)
mazer.forward(1000)
mazer.penup()
wall_drawer = mazer.Turtle()
wall_drawer.hideturtle()
wall_drawer.speed(0)
wall_drawer.pensize(5)
path_points = [] #my savior
WALL_THRESHOLD = 6 #how many walls can be generated in a single cell before its too many
wall_components = {
    (x, y): (x, y)
    for x in range(-500, 501, 100)
    for y in range(-500, 501, 100)
}


def find_wall_component(point):
    if wall_components[point] != point:
        wall_components[point] = find_wall_component(wall_components[point])
    return wall_components[point]


def connect_wall_points(start, end):
    start_component = find_wall_component(start)
    end_component = find_wall_component(end)
    if start_component == end_component:
        return False
    wall_components[end_component] = start_component
    return True


for coordinate in range(-500, 500, 100):
    connect_wall_points((coordinate, -500), (coordinate + 100, -500))
    connect_wall_points((coordinate, 500), (coordinate + 100, 500))
    connect_wall_points((-500, coordinate), (-500, coordinate + 100))
    connect_wall_points((500, coordinate), (500, coordinate + 100))


def stamp_path(): #originally i just used this over and over, but i wanted it to be shorter
    path_points.append(mazer.position())
    mazer.stamp()


def wall_intersects_path(x, y, horizontal):
    wall_half_width = 2.5
    if horizontal:
        wall_left = x
        wall_right = x + 95
        wall_bottom = y - wall_half_width
        wall_top = y + wall_half_width
    else:
        wall_left = x - wall_half_width
        wall_right = x + wall_half_width
        wall_bottom = y - 95 - wall_half_width
        wall_top = y + wall_half_width

    for (path_x1, path_y1), (path_x2, path_y2) in zip(path_points, path_points[1:]):
        path_left = min(path_x1, path_x2) - wall_half_width
        path_right = max(path_x1, path_x2) + wall_half_width
        path_bottom = min(path_y1, path_y2) - wall_half_width
        path_top = max(path_y1, path_y2) + wall_half_width
        if (
            path_left <= wall_right
            and path_right >= wall_left
            and path_bottom <= wall_top
            and path_top >= wall_bottom
        ):
            return True
    return False


def maze_generator(random_walls,x,y,horizontal=False):
    edge_wall = horizontal and (y == 400 or x == -400)
    if not (edge_wall or 1 <= random_walls <= WALL_THRESHOLD):
        return
    if wall_intersects_path(x, y, horizontal):
        return

    start = (x, y)
    end = (x + 100, y) if horizontal else (x, y - 100)
    if not connect_wall_points(start, end):
        return

    wall_drawer.penup()
    wall_drawer.goto(x, y)
    wall_drawer.setheading(0 if horizontal else 270)
    wall_drawer.pendown()
    wall_drawer.forward(95)
    wall_drawer.penup()


def correct_path(color,size):
    path_points.clear()
    mazer.speed(0)
    mazer.penup()
    mazer.home()
    mazer.goto(250,450)
    mazer.color(color)
    mazer.shape("square")
    mazer.shapesize(size)
    mazer.setheading(0)
    mazer.right(90)
    stamp_path()
    mazer.forward(-20)
    for _ in range(10):
        stamp_path()
        mazer.forward(12)
    mazer.left(90)
    for _ in range(10):
        stamp_path()
        
        mazer.forward(10)
    mazer.right(90)
    for _ in range(30):
        stamp_path()
        mazer.forward(10)
    mazer.right(90)
    for _ in range(20):
        stamp_path()
        mazer.forward(10)
    mazer.left(90)
    for _ in range(30):
        stamp_path()
        mazer.forward(10)
    mazer.right(90)
    for _ in range(30):
        stamp_path()
        mazer.forward(10)
    mazer.left(90)
    for _ in range(20):
        stamp_path()
        mazer.forward(10)
    mazer.right(90)
    for _ in range(35):
        stamp_path()
        mazer.forward(10)


correct_path("white", 4)
for x in range(1,10):
    value1 = random.randrange(1,12)
    grid_x = 500-(x*100)
    maze_generator(value1,grid_x,400)
    maze_generator(random.randrange(1,12),grid_x,400,horizontal=True)
    for y in range(1,10):
        value2 = random.randrange(1,13)
        grid_y = 500-(y*100)
        maze_generator(value2,grid_x,grid_y)
        maze_generator(random.randrange(1,13),grid_x,grid_y,horizontal=True)

for x in range(-400,401,100):
    maze_generator(1,x,500)
for y in range(-400,401,100):
    maze_generator(1,-500,y,horizontal=True)

canvas = mazer.getcanvas()
for item in canvas.find_all():
    if canvas.type(item) == "line":
        canvas.itemconfig(item, capstyle="projecting",joinstyle ="miter")
if input("do you want to see the correct path? (type 'yes' and press enter to see it)").lower() == "yes":
    correct_path("green", 1)
mazer.exitonclick()
