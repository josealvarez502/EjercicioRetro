# Funciones en python
#Jose Angel Alvarez

#Funcion para calcular horas totales de trabajadas
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("Jose")
print(Fore.RED + titulo + Style.RESET_ALL)

def calcular_horas_totales(lunes,martes,miercoles,jueves,viernes):
    # Suma las horas de cada dia de lunes a viernes
    total = lunes + martes + miercoles + jueves + viernes
    return total #Devuelve la suma
#Solicitamos horas trabajadas por cada dia de lunes a viernes
lunes = float(input("🥳 Ingrese las horas trabajadas el lunes: "))
martes = float(input("😊ingrese las hoiras trabajadas el marte: "))
miercoles = float(input("😂ingrese las horas trabajadas el miercoles: "))
jueves = float(input("🤣ingrese las horas trabajadas de jueves: "))
viernes = float (input("😒ingrese las horas trabajadas de viernes: "))

# Llamamos a la funcion con los datos ingresados
total_semana = calcular_horas_totales(lunes, martes, miercoles, jueves, viernes)

#Mostramos el total de horas al usuario
print("🥸Total de horas trabajadas ben la semana:", total_semana)