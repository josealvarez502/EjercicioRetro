# Prof. Christian
# Lista que almacenará los productos del inventario
inventario = []
catalogo = []
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("Jose")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

# Mensaje de bienvenida
print("🧾 Bienvenido al Sistema de Gestión de Ferretería\n")

# Bucle principal del sistema
while True:
    # Mostrar el menú de opciones
    print("Seleccione una opción:")
    print("1. Agregar producto")
    print("2. Eliminar producto")
    print("3. Mostrar inventario")
    print("4. Salir")

    # Capturar opción del usuario
    opcion = input("Ingrese el número de la opción deseada: ")

    # Opción 1: Agregar producto
    if opcion == "1":
        producto = input("Ingrese el nombre del producto a agregar: ").strip()
        inventario.append(producto)
        print(f"✔ Producto '{producto}' agregado al inventario.\n")

    # Opción 2: Eliminar producto
    elif opcion == "2":
        producto = input("Ingrese el nombre del producto a eliminar: ").strip()
        if producto in inventario:
            inventario.remove(producto)
            print(f"🗑 Producto '{producto}' eliminado del inventario.\n")
        else:
            print(f"⚠ El producto '{producto}' no se encuentra en el inventario.\n")

    # Opción 3: Mostrar inventario actual
    elif opcion == "3":
        if len(inventario) == 0:
            print("📦 El inventario está vacío.\n")
        else:
            print("\n📋 Inventario actual:")
            for i, producto in enumerate(inventario, start=1):
                print(f"{i}. {producto}")
            print()

    # Opción 4: Salir del sistema
    elif opcion == "4":
        print("👋 Gracias por usar el sistema de ferretería. ¡Hasta pronto!")
        break

    # Opción inválida
    else:
        print("❌ Opción inválida. Ingrese un número del 1 al 4.\n")