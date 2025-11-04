import turtle as t

colors = ('red', 'orange', 'yellow', 'green', 'blue', 'indigo', 'violet')

t.pensize(8)

for color in colors:
    t.pencolor(color)
    t.fd(100)
    t.rt(360 / 7)

# Keep the window open until user closes it
t.done()

