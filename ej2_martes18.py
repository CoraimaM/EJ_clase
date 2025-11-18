# Triángulo de 4 con espacios en blanco
altura = int(input("Dime la altura de la pirámide: "))

for i in range(altura):
    if i == 0:
        print('4')
    elif i == altura - 1:
        print('4 ' * (altura - 1) + '4')
    else:
        espacios = ' ' * (2 * i - 1)
        print('4' + espacios + '4')