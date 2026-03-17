def generar_arbol():
    """Genera un árbol navideño con colores"""
    altura = 8
    ancho_tronco = 3
    adornos = True
    hoja = []

    VERDE = "\033[92m"
    ROJO = "\033[91m"
    AMARILLO = "\033[93m"
    RESET = "\033[0m"

    for i in range(altura):
        nivel = 2 * i + 1
        espacios = altura - i - 1
        
        # hojas verdes
        fila = " " * espacios + (VERDE + "o" * nivel + RESET) + " " * espacios

        if adornos and i % 2 == 1:
            mitad = len(fila) // 2
            if mitad > 1:
                # adorno rojo
                fila = fila[:mitad-1] + ROJO + "*" + RESET + fila[mitad:]
        
        hoja.append(fila)

    tronco_altura = max(2, altura // 4)
    for _ in range(tronco_altura):
        hoja.append(" " * (altura - 1) + AMARILLO + "|" * ancho_tronco + RESET)

    # base
    hoja.append(" " * (altura - 2) + AMARILLO + "-----" + RESET)

    return "\n".join(hoja)


def main():
    print("Generador de árbol navideño 🎄")
    print("\n" + generar_arbol())


if __name__ == "__main__":
    main()