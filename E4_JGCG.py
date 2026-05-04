# Jose Gabriel Cabrera Gómez
# Funciones en Python

import pyfiglet

titulo = pyfiglet.figlet_format("Gabriel Cabrera")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW)

# Definimos la funcion factura
def factura(cantidad, porcentaje=21):
    # Devuelve el total de la factura
    return cantidad + cantidad*porcentaje/100

# Imprimimos el resultado de la factura
print(factura(1300,15))
print(factura(1350))