# Funciones en python
#Jose Angel Alvarez Gomez

# Funcion para concatenhar tres proyectos en una sola cadena
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("Jose")
print(Fore.BLUE + titulo + Style.RESET_ALL)

def concatenar_proyectos(p1, p2, p3):
    resultado = p1 + "|" + p2 + "|" + p3
    return resultado
#Solicitamos los nombres de tres proyectos
proyecto1 = input("🥇 Nombre del proyecto 1: ")
proyecto2 = input("🥈 Nombre del proyecto 2: ")
proyecto3 = input ("🥉 Nombre del proyecto 3: ")

#Llamamos a la funcion para combinar los nombres
lista = concatenar_proyectos(proyecto1, proyecto2, proyecto3)

#Mostramos la lista de proyectos en una sola linea
print("❇️ Proyectos activos:", lista)