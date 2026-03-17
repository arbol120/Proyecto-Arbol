import turtle
import random

def dibujar_arbol(longitud_rama, t):
    if longitud_rama > 8:

        if longitud_rama < 40:
            t.color("pink")    
        else:
            t.color("red")   
        
        t.pensize(longitud_rama / 10)
        
        t.forward(longitud_rama)
        
        angulo = 15
        reduccion = 15
        
        t.right(angulo)
        dibujar_arbol(longitud_rama - reduccion, t)
        
        t.left(angulo * 2)
        dibujar_arbol(longitud_rama - reduccion, t)
        
        t.right(angulo)
        t.up() #
        t.backward(longitud_rama)
        t.down()

def main():
    t = turtle.Turtle()
    ventana = turtle.Screen()
    ventana.bgcolor("#7F86D4") 
    
    t.left(90)
    t.up()
    t.backward(200)
    t.down()
    t.speed(0) 
    
    dibujar_arbol(80, t)
    ventana.exitonclick()

main()