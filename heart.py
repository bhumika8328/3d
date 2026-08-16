import turtle
import math
import random
import colorsys


def main():
    screen = turtle.Screen()
    screen.setup(width=800, height=800)
    screen.bgcolor("black")
    screen.title("Nebula Heart")

    screen.tracer(0)

    particles = []
    swarm_size = 500

    for i in range(swarm_size):

        p = turtle.Turtle(shape="circle")
        p.penup()
        p.speed(0)
        p.shapesize(0.15)

        # Heart equation
        t = random.uniform(0, 2 * math.pi)

        x = 16 * math.sin(t) ** 3
        y = (13 * math.cos(t)
             - 5 * math.cos(2*t)
             - 2 * math.cos(3*t)
             - math.cos(4*t))

        # Increase size
        x = x * 15
        y = y * 15

        p.goto(x, y)

        # Random glowing colors
        r, g, b = colorsys.hsv_to_rgb(
            random.random(),
            1,
            1
        )

        p.color(r, g, b)

        particles.append(p)

    screen.update()
    turtle.done()


if __name__ == "__main__":
    main()