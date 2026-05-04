# Jose Gabriel Cabrera Gómez
# Funciones en Python

import pyfiglet

titulo = pyfiglet.figlet_format("Gabriel Cabrera")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW)

# Definimos una funcion que calcula el maximo comun divisor
# de los numeros
def mcd(entero1, entero2):
    # Devuelve el máximo común divisor de entero1 y entero2.

    rest = 0
    while(entero2 > 0):
        rest = entero2
        entero2 = entero1 % entero2
        entero1 = rest
    return entero1

# Definimos una funcion que calcula el minimo comun multiplo de los 
# numeros ingresados
def mcm(entero1, entero2):
    # Devuelve el mínimo común múltiplo de n y m.

    if entero1 > entero2:
        mayor = entero1
    else:
        mayor = entero2
    while (mayor % entero1 != 0) or (mayor % entero2 != 0):
        mayor += 1
    return mayor

# Imprimimos el resultado de mcd y mcm
print(mcd(12,24))
print(mcm(16,24))