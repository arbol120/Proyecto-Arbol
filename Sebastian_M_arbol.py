import matplotlib.pyplot as plt
import numpy as np

def draw_branch(x, y, angle, length, width, ax):
    if length < 2:
        return
    
    # Calcular el punto final de la rama
    x_end = x + length * np.cos(np.radians(angle))
    y_end = y + length * np.sin(np.radians(angle))
    
    # Dibujar la rama
    ax.plot([x, x_end], [y, y_end], color='brown' if length > 10 else 'green', 
            linewidth=width, solid_capstyle='round')
    
    # Recursión para las ramas hijas
    new_length = length * 0.75
    new_width = width * 0.7
    
    # Rama izquierda
    draw_branch(x_end, y_end, angle + 25, new_length, new_width, ax)
    # Rama derecha
    draw_branch(x_end, y_end, angle - 25, new_length, new_width, ax)

def main():
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_aspect('equal')
    ax.axis('off')
    
    # Iniciar el dibujo del árbol (tronco)
    draw_branch(0, 0, 90, 40, 10, ax)
    
    plt.savefig('arbol_generado.png', bbox_inches='tight', pad_inches=0, transparent=True)
    print("Imagen guardada como arbol_generado.png")

if __name__ == "__main__":
    main()