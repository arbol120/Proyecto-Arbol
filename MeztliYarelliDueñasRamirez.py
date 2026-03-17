import matplotlib.pyplot as plt
import matplotlib.patches as patches

def dibujar_arbol_navideno():
    fig, ax = plt.subplots(figsize=(6, 8))

    # 1. Tronco
    tronco = patches.Rectangle((2.5, 0), 1, 2, color='saddlebrown')
    ax.add_patch(tronco)

    # 2. Hojas (Copa del árbol)
    ax.add_patch(patches.Polygon([[0, 2], [6, 2], [3, 5]], color='forestgreen'))
    ax.add_patch(patches.Polygon([[0.5, 4], [5.5, 4], [3, 6.5]], color='limegreen'))
    ax.add_patch(patches.Polygon([[1, 5.5], [5, 5.5], [3, 8]], color='greenyellow'))

    # 3. La Estrella (Punta del árbol)
    # RegularPolygon((x, y), numVertices, radius, orientation)
    # Para una estrella usamos una lógica de polígono con picos
    estrella = patches.RegularPolygon((3, 8), numVertices=5, radius=0.4, 
                                      orientation=0, color='gold', zorder=5)
    ax.add_patch(estrella)

    # 4. Frutas Variadas (Esferas)
    # Manzanas
    ax.add_patch(patches.Circle((2, 3.5), 0.15, color='red'))
    ax.add_patch(patches.Circle((4, 4.5), 0.15, color='red'))

    # Duraznos
    ax.add_patch(patches.Circle((2.5, 5.5), 0.18, color='peru')) 
    ax.add_patch(patches.Circle((3.5, 3.2), 0.18, color='sandybrown'))

    # Plátanos
    platano1 = patches.Arc((1.5, 2.5), 0.5, 0.3, theta1=0, theta2=150, color='gold', lw=4)
    platano2 = patches.Arc((4.5, 4.0), 0.5, 0.3, theta1=20, theta2=170, color='yellow', lw=4)
    ax.add_patch(platano1)
    ax.add_patch(platano2)

    # Configuración final
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 9)
    ax.set_aspect('equal')
    plt.axis('off')
    plt.title("Arbol120 Navideño")
    
    plt.show()

dibujar_arbol_navideno()