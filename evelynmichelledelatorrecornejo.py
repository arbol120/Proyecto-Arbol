def arbol_navideno(altura):
    """Crea un árbol navideño con decoraciones"""
    import random
    
    decoraciones = ["o", "@", "$", "&","*","#","%","X"]
    
    for i in range(altura):
        espacios = altura - i - 1
        print(" " * espacios, end="")
        
        if i == 0:
            print("★")
            continue
        
        for j in range(2 * i + 1):
            if random.random() < 0.3 and i > 1:  # 30% de probabilidad de decoración
                print(random.choice(decoraciones), end="")
            else:
                print("^", end="")
        print()
    
    # Tronco
    for _ in range(3):
        print(" " * (altura - 1) + "|")

# Ejemplo
print("\nÁRBOL NAVIDEÑO:")
arbol_navideno(7)