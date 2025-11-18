altura = int(input("Dime la altura de la pirámide: "))

# Mitad superior
for i in range(altura):
    espacios_externos = ' ' * (altura - i - 1)
    if i == 0:
        # Primer asterisco
        print(espacios_externos + '*')
    else:
        # Líneas espacio + asterisco
        espacios_internos = ' ' * (i - 1)
        print(espacios_externos + '*' + espacios_internos + '*')

# Mitad inferior
for i in range(altura - 2, -1, -1):
    espacios_externos = ' ' * (altura - i - 1)
    if i == 0:
        # Última línea: asterisco solo
        print(espacios_externos + '*')
    else:
        # Líneas con asterisco + espacio
        espacios_internos = ' ' * (i - 1)
        print(espacios_externos + '*' + espacios_internos + '*')
