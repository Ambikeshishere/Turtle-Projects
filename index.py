import turtle
from PIL import Image

img = Image.open("Image.png")
img = img.resize((50, 100))  # resize for speed

t = turtle.Turtle()
t.speed(0)
turtle.colormode(255)

for y in range(img.height):
    for x in range(img.width):
        r, g, b = img.getpixel((x, y)) # pyright: ignore[reportGeneralTypeIssues]
        t.penup()
        t.goto(x, -y)
        t.pendown()
        t.dot(5, (r, g, b))

turtle.done()