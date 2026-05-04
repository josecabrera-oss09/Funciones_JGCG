# Jose Gabriel Cabrera Gómez
# Funciones en Python

import pyfiglet

titulo = pyfiglet.figlet_format("Gabriel Cabrera")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW)


def decimal(numero):
    # Devuelve el número decimal correspondiente al numero ingresado.

    numero = list(numero)
    numero.reverse()
    decimal = 0
    for i in range(len(numero)):
        decimal += int(numero[i]) * 2 ** i
    return decimal


def binario(numero):
    # Devuelve el número binario correspondiente al numero ingresado.

    binary = []
    while numero > 0:
        binary.append(str(numero % 2))
        numero //= 2
    binary.reverse()
    return ''.join(binary)

print(decimal('10110'))
print(binario(22))
print(decimal(binario(22)))
print(binario(decimal('10110')))