#judah beagley, period one, maze runner
import random
import turtle as mazer
mazer.hideturtle()
mazer.shape("square")
mazer.pensize(10)
mazer.penup()
mazer.goto(250,250)
mazer.pendown()
mazer.right(90)
mazer.forward(500)
mazer.right(90)
mazer.forward(500)
mazer.right(90)
mazer.forward(500)
mazer.right(90)
mazer.forward(500)
mazer.penup()
def maze_generator(random_walls,x,y):
    mazer.speed(0)
    mazer.penup()
    if random_walls == 1:
        if random_walls == 1:
            mazer.goto(x,y)
            mazer.pendown()
            mazer.right()
canvas = mazer.getcanvas()
for item in canvas.find_all():
    if canvas.type(item) == "line":
        canvas.itemconfig(item, capstyle="projecting",joinstyle ="miter")
mazer.exitonclick()