# Jose Gabriel Cabrera Gómez
# Funciones en Python

import pyfiglet

titulo = pyfiglet.figlet_format("Gabriel Cabrera")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW)

# Definimos una funcion que calcule los cuadrados de la lista ingresada
def cuadrados(muestra):
    # Devuelve una lista con los cuadrados de los numeros
    list = []
    for i in muestra:
        list.append(i**2)
    return list

# Imprimimos los cuadrados
print(cuadrados([1, 2, 3, 4, 5]))
print(cuadrados([2.6, 5.3, 7.8, 8.7, 11.1, 13.2]))