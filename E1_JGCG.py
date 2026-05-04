# Jose Gabriel Cabrera Gómez
# Funciones en Python

import pyfiglet

titulo = pyfiglet.figlet_format("Gabriel Cabrera")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW)

# Definimos una funcion llamada saludar
def saludar(): 
    # Esta linea se ejecutara cuando se llame la funcion
    print("¡Hola amiga!")
    
# Llamamos (ejecutamos) la funcion
saludar()