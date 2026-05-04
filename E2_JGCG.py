# Jose Gabriel Cabrera Gómez
# Funciones en Python

import pyfiglet

titulo = pyfiglet.figlet_format("Gabriel Cabrera")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW)

# Definimos una funcion llamada saludar
def saludar_persona(nombre): 
    print("Hola", nombre)
    
# Llamamos (ejecutamos) la funcion
saludar_persona("Gabriel")