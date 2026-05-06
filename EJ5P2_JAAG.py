#Funciones python
#Jose Angel Alvarez

#Funcion que muestra una lista de tareas asignadas
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("Jose")
print(Fore.YELLOW + titulo + Style.RESET_ALL)

def mostrar_tareas(t1, t2, t3, t4):
    # Une cada tarea en formato de lista
    resumen = "Tareas asignadas: \n- " + t1 + "\n- " + t2 + "\n- " + t3 + "\n- " + t4
    return resumen # Devuelve el resumen completo

# Solicitamos al usuario cuatro tareas
tarea1 = input("Ingrese tarea 1: ")
tarea2 = input("Ingrese tarea 2: ")
tarea3 = input("Ingrese tarea 3: ")
tarea4 = input("Ingrese tarea 4: ")



#Obtenemos el resumen usando la funcion
resultado = mostrar_tareas(tarea1, tarea2, tarea3, tarea4)

# Mostramos las tareas
print("Resumen de tareas: \n" + resultado)