def dibujar_arbol(altura):
    
    for i in range(altura):
        
        print(' ' * (altura - i - 1) + '*' * (2 * i + 1))
    
    
    for j in range(2):
        print(' ' * (altura - 1) + '|')

def dibujar_arbol(altura):
    # Dibujar las ramas
    for i in range(altura):
        # Imprime espacios para centrar y luego los asteriscos
        print(' ' * (altura - i - 1) + '*' * (2 * i + 1))
    
    # Dibujar el tronco (una pequeña base)
    for j in range(2):
        print(' ' * (altura - 1) + '|')

# Cambia este número para que el árbol sea más grande o pequeño
altura_deseada = 10
dibujar_arbol(altura_deseada)

altura_deseada = 10
dibujar_arbol(altura_deseada)