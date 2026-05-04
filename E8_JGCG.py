# Jose Gabriel Cabrera Gómez
# Funciones en Python

import pyfiglet

titulo = pyfiglet.figlet_format("Gabriel Cabrera")

from colorama import init, Fore, Back, Style
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW)

# Definimos una funcion que calcula los cuadrados de los numeros.
def square(lista):
    # Devuelve una lista con los cuadrados de los números
    list = []
    for i in lista:
        list.append(i**2)
    return list

def estadisticas(lista):

    # Devuelve un diccionario con la media, varianza y 
    # desviación típica de los números

    estadistica = {}
    estadistica['media'] = sum(lista)/len(lista)
    estadistica['varianza'] = sum(square(lista))/len(lista)-estadistica['media']**2
    estadistica['desviacion tipica'] = estadistica['varianza']**0.5
    return estadistica

# Imprimimos las estadisticas
print(estadisticas([1, 2, 3, 4, 5]))
print(estadisticas([1.3, 3.3, 5.8, 7.7, 10.1, 13.4]))