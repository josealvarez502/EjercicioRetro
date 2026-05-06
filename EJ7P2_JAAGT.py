# Jose Angel Alvarez

# Lista que almacena los libros del catálogo
catalogo = []
import pyfiglet
from colorama import Fore, Style

titulo = pyfiglet.figlet_format("Jose")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

# Mensaje de bienvenida
print("📚 Bienvenido al Sistema de Gestión de Biblioteca\n")

# Bucle principal del sistema
while True:
    # Menú de opciones
    print("Seleccione una opción:")
    print("1. Agregar un libro")
    print("2. Eliminar un libro")
    print("3. Mostrar catálogo de libros")
    print("4. Salir")

    # Entrada del usuario
    opcion = input("Ingrese el número de la opción deseada: ")

    # Opción 1: Agregar libro
    if opcion == "1":
        libro = input("Ingrese el nombre del libro a agregar: ").strip()
        catalogo.append(libro)
        print(f"✅ Libro '{libro}' agregado al catálogo.\n")

    # Opción 2: Eliminar libro
    elif opcion == "2":
        libro = input("Ingrese el nombre del libro a eliminar: ").strip()
        if libro in catalogo:
            catalogo.remove(libro)
            print(f"🗑️ Libro '{libro}' eliminado del catálogo.\n")
        else:
            print(f"⚠️ El libro '{libro}' no se encuentra en el catálogo.\n")

    # Opción 3: Mostrar catálogo
    elif opcion == "3":
        if len(catalogo) == 0:
            print("📭 El catálogo está vacío. No hay libros registrados.\n")
        else:
            print("\n📚 Catálogo de Libros:")
            for i, libro in enumerate(catalogo, start=1):
                print(f"{i}. {libro}")
            print()

    # Opción 4: Salir
    elif opcion == "4":
        print("👋 Gracias por usar el sistema de biblioteca. ¡Hasta pronto!")
        break

    # Opción inválida
    else:
        print("❌ Opción inválida. Ingrese un número del 1 al 4.\n")