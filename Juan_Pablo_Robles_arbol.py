import random

altura = 6
ancho_maximo = (altura * 2) - 1

adornos = ['o', '@', '+', 'x']

print("★".center(ancho_maximo))

for i in range(1, altura + 1):
    fila = ""
    cantidad_caracteres = 2 * i - 1
    
    for _ in range(cantidad_caracteres):
        if random.random() < 0.30:
            fila += random.choice(adornos)
        else:
            fila += "*"
            
    print(fila.center(ancho_maximo))

altura_tronco = 2
for i in range(altura_tronco):
    print("||".center(ancho_maximo))