# Jose Gabriel Cabrera Gómez
# Funciones en Python

import pyfiglet

titulo = pyfiglet.figlet_format("Gabriel Cabrera")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW)

# Definimos la funcion llamada factorial
def factorial(n):

    contador = 1
    for i in range(n):
        contador *= i+1
    return contador

print(factorial(2))
print(factorial(15))