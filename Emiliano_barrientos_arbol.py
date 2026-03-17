import random

def arbol_navidad(altura):
    decoraciones = ["*", "o", "@", "+"]
    
    for i in range(altura):
        espacios = " " * (altura - i - 1)
        linea = ""
        for j in range(2 * i + 1):
            if random.random() < 0.2:
                linea += random.choice(decoraciones)
            else:
                linea += "^"
        print(espacios + linea)
    
    # Tronco
    for _ in range(2):
        print(" " * (altura - 1) + "|")

arbol_navidad(10)