import turtle
import math
import random

pantalla = turtle.Screen()
pantalla.bgcolor("White")
pantalla.setup(width=800, height=600)

lapiz = turtle.Turtle()
lapiz.speed(0)
lapiz.left(90)
lapiz.up()
lapiz.goto(0, -300)
lapiz.down()
lapiz.hideturtle()

def arbol(tamaño, profundidad):
    if profundidad == 0:
        # hoja
        lapiz.color("green")
        lapiz.begin_fill()
        lapiz.circle(4)
        lapiz.end_fill()

        # manzanas
        if random.random() < 0.2:
            lapiz.color("red")
            lapiz.begin_fill()
            lapiz.circle(2)
            lapiz.end_fill()

        # 🌸 pequeña mejora: flores
        if random.random() < 0.15:
            lapiz.color("pink")
            lapiz.begin_fill()
            lapiz.circle(2)
            lapiz.end_fill()

        lapiz.color("brown")
        return
    
    lapiz.color("brown")
    lapiz.pensize(profundidad)
    lapiz.forward(tamaño)

    ang1 = random.randint(15, 45)
    ang2 = random.randint(15, 45)
    factor1 = random.uniform(0.6, 0.8)
    factor2 = random.uniform(0.6, 0.8)

    lapiz.left(ang1)
    arbol(tamaño * factor1, profundidad - 1)

    lapiz.right(ang1 + ang2)
    arbol(tamaño * factor2, profundidad - 1)

    lapiz.left(ang2)
    lapiz.backward(tamaño)

arbol(100, 5)
turtle.done()