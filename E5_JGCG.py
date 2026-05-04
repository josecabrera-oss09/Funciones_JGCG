# Jose Gabriel Cabrera Gómez
# Funciones en Python

import pyfiglet

titulo = pyfiglet.figlet_format("Gabriel Cabrera")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW)

# Definimos la funcion para que calcule el area del circulo
def area_circulo(radio):
    # Devuelve el area del circulo
    pi = 3.1415
    return pi*radio**2

# Definimos la funcion para que calcule el volumen del cilindro
def volumen_cilindro(radio, altura):
    # Devuelve el volumen del cilindro
    return area_circulo(radio)*altura

# Imprimimos el volumen del cilindro
print(volumen_cilindro(6,8))