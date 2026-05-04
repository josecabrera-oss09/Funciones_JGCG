# Jose Gabriel Cabrera Gómez
# Funciones en Python

import pyfiglet

titulo = pyfiglet.figlet_format("Gabriel Cabrera")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW)

# Definimos la funcion que contara las palabras ingresadas 
def contador_palabras(texto):

    # Devuelve un diccionario con pares palabra:
    # frecuencia con las palabras contenidas en el texto y 
    # su frecuencia.

    texto = texto.split()
    palabras = {}
    for i in texto:
        if i in palabras:
            palabras[i] += 1
        else:
            palabras[i] = 1
    return palabras

# Definimos la funcion que contara las palabras mas repeditas
def mas_repetidas(palabras):
    palabra_max= ''
    frecuencia_max = 0
    for palabras, frecuencia in palabras.items():
        if frecuencia > frecuencia_max:
            palabra_max = palabras
            frecuencia_max = frecuencia
    return palabra_max, frecuencia_max

texto = "Hola, Hola, Hola, ¿Como te encuentras hoy?"
print(contador_palabras(texto))
print(mas_repetidas(contador_palabras(texto)))