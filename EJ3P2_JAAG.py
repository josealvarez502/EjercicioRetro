# Funciones en python
#Jose Angel Alvarez

#Funcion que calcula el pago totañ multiplicado horas x tarifa
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("Jose")
print(Fore.CYAN + titulo + Style.RESET_ALL)

def calcular_pago(horas, tarifa):
    total = horas * tarifa
    return total
#Solicitamos cantidad de horas trabajadas
horas = float(input("⌚ingrese cantidad de horas trabajadas: "))
#Solicitamos tarifa por hora
tarifa = float(input("📇Ingrese la tarifa por hora: "))
#Llamamos a la funcion para obtener el pago total
pago = calcular_pago(horas, tarifa)
# Mostramos el pago total de ussuario
print("💳 El pago total es: Q", pago)