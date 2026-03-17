import turtle 

t = turtle.Turtle()

t.pensize(5)

t.left(90)
t.forward(100)

# rama derecha
t.pensize(3)   
t.right(45)
t.forward(50)

t.color("green")
t.dot(20)
t.color("brown")

t.backward(50)

# rama izquierda
t.left(90)
t.forward(50)

t.color("green")
t.dot(20)
t.color("brown")

t.backward(50)

t.right(45)
t.pensize(5)   
t.backward(100)

turtle.done()