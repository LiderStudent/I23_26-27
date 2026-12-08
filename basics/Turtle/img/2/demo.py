import turtle

t = turtle.Turtle()
t.speed(5)

def draw_polygon(sides, size):
    for i in range(sides):
        t.forward(size)
        t.left(360 / sides)


turtle.done()