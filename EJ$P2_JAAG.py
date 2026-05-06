#Funciones python
#Jose Angel Alvarez

#Funcion que genera un correo institucional con formato.apellido@dominio
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("Jose")
print(Fore.YELLOW + titulo + Style.RESET_ALL)

def generar_correo(nombre, apellido, dominio):
    #convierte todo a minuscula y construye correo
    correo = nombre.lower() + "." + apellido.lower() + "@" + dominio.lower()
    return correo
# Solicitamos sus datoss al usuario
nombre = input("💳Ingrese su nombre: ")
apellido = input("💳Ingrese su apellido: ")
dominio = input("📇Ingrese el dominio de la empresa (ej: empresa.com): ")

#Generamos el correo usando la funcion
correo_final = generar_correo(nombre, apellido, dominio)
#Mostramos el correo resultante
print("🔶 Su correo institucional es:", correo_final)