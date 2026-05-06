# Jose Angel Alvarez

menu = []

import pyfiglet
from colorama import Fore, Style

titulo = pyfiglet.figlet_format("Jose")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print("📇 Bienvenido al sistema de menú de Restaurante\n")

# Bucle principal
while True:
    print("\nSeleccione una opcion:")
    print("1. Agregar un plato")
    print("2. Eliminar un plato")
    print("3. Mostrar el menú actual")
    print("4. Salir")

    opcion = input("Ingrese el numero de la opcion deseada: ")

    # Opción 1
    if opcion == "1":
        nuevo_plato = input("Ingrese el nombre del plato a agregar: ").strip()
        menu.append(nuevo_plato)
        print(f"👨‍🍳 Plato '{nuevo_plato}' agregado correctamente al menú.")

    # Opción 2
    elif opcion == "2":
        eliminar_plato = input("Ingrese el nombre del plato a eliminar: ").strip()
        if eliminar_plato in menu:
            menu.remove(eliminar_plato)
            print(f"🗑️ Plato '{eliminar_plato}' eliminado correctamente.")
        else:
            print(f"❌ Plato '{eliminar_plato}' no se encuentra en el menú.")

    # Opción 3
    elif opcion == "3":
        if len(menu) == 0:
            print("📭 El menú está vacío. No hay platos registrados.")
        else:
            print("\n🍽️ Menú del Restaurante:")
            for idx, plato in enumerate(menu, start=1):
                print(f"{idx}. {plato}")

    # Opción 4
    elif opcion == "4":
        print("👨‍🍳 Gracias por usar el sistema. ¡Hasta pronto!")
        break

    # Opción inválida
    else:
        print("❌ Opción inválida. Por favor ingrese un número del 1 al 4.")

