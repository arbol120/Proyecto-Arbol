import turtle

pantalla = turtle.Screen()
pantalla.bgcolor("skyblue")

arbol = turtle.Turtle()
arbol.speed(3)

# Tronco
arbol.color("brown")
arbol.begin_fill()
arbol.forward(20)
arbol.left(90)
arbol.forward(60)
arbol.left(90)
arbol.forward(40)
arbol.left(90)
arbol.forward(60)
arbol.left(90)
arbol.forward(20)
arbol.end_fill()

# Hojas
arbol.penup()
arbol.goto(0, 60)
arbol.pendown()

arbol.color("green")
arbol.begin_fill()
arbol.circle(50)
arbol.end_fill()

arbol.hideturtle()
turtle.done()

#Version 2
arbol.penup()
arbol.goto(30, 70)
arbol.pendown()

arbol.color("green")
arbol.begin_fill()
arbol.circle(20)
arbol.end_fill()

arbol.hideturtle()
turtle.done()
