# ======================================================================
#  SISTEMA DE GESTIÓN - TORNEO FICTICIO DE MORENO
#  Interfaz de Usuario por Consola (Menú Principal)
# ======================================================================

import database
import gestion_equipos_TFI as crud
from colorama import init, Fore, Style

# Inicializar colorama para que los colores funcionen correctamente
init(autoreset=True)

# Definición de colores (Mística de San Lorenzo)
COLOR_ENCABEZADO = Fore.BLUE + Style.BRIGHT  # Azul
COLOR_MENU = Fore.RED + Style.BRIGHT         # Bordó/Rojo
COLOR_EXITO = Fore.GREEN + Style.BRIGHT
COLOR_ERROR = Fore.RED + Style.BRIGHT
COLOR_ALERTA = Fore.YELLOW + Style.BRIGHT

def mostrar_encabezado():
    """Muestra el título del sistema con el color azul del Ciclón."""
    print(COLOR_ENCABEZADO + "\n" + "=" * 55)
    print(COLOR_ENCABEZADO + "   ⚽ SISTEMA DE GESTIÓN - TORNEO MORENO ⚽")
    print(COLOR_ENCABEZADO + "   Desarrollado para el TFI de Python")
    print(COLOR_ENCABEZADO + "=" * 55)

def pedir_opcion():
    """Muestra el menú de opciones en rojo y devuelve la opción elegida."""
    print(COLOR_MENU + "\n--- MENÚ DE OPCIONES ---")
    print(COLOR_MENU + "1. Agregar nuevo equipo")
    print(COLOR_MENU + "2. Listar todos los equipos")
    print(COLOR_MENU + "3. Actualizar puntos y presupuesto")
    print(COLOR_MENU + "4. Eliminar un equipo")
    print(COLOR_MENU + "5. Buscar equipo por nombre")
    print(COLOR_MENU + "6. Salir del sistema")
    print(COLOR_MENU + "-" * 55)
    return input(COLOR_ENCABEZADO + "Elegí una opción (1-6): ").strip()

def menu_principal():
    """
    Función principal que inicializa la base de datos y ejecuta
    el bucle interactivo del menú.
    """
    # Nos aseguramos de que la tabla exista antes de arrancar
    database.crear_tabla()
    
    while True:
        mostrar_encabezado()
        opcion = pedir_opcion()
        
        if opcion == "1":
            # --- AGREGAR EQUIPO ---
            print(COLOR_ENCABEZADO + "\n--- AGREGAR EQUIPO ---")
            nombre = input("Nombre del equipo: ").strip()
            circuito = input("Circuito (ej. C0, C10): ").strip().upper()
            zona = input("Zona (ej. A, B): ").strip().upper()
            
            while True:
                try:
                    presupuesto = float(input("Presupuesto asignado ($): "))
                    if presupuesto < 0:
                        print(COLOR_ERROR + "❌ El presupuesto no puede ser negativo.")
                        continue
                    break
                except ValueError:
                    print(COLOR_ERROR + "❌ Error: Ingresá un número válido.")
            
            # Llamamos a la función de crud.py
            crud.agregar_equipo(nombre, circuito, zona, presupuesto)
            
        elif opcion == "2":
            # --- LISTAR EQUIPOS ---
            crud.listar_equipos()
            
        elif opcion == "3":
            # --- ACTUALIZAR EQUIPO ---
            print(COLOR_ENCABEZADO + "\n--- ACTUALIZAR EQUIPO ---")
            crud.listar_equipos() # Mostramos los equipos para que vea los IDs
            
            while True:
                id_str = input("\nID del equipo a actualizar: ").strip()
                if id_str.isdigit():
                    id_equipo = int(id_str)
                    break
                else:
                    print(COLOR_ERROR + "❌ Error: El ID debe ser un número entero.")
            
            while True:
                puntos_str = input("Nuevos puntos: ").strip()
                if puntos_str.isdigit():
                    nuevos_puntos = int(puntos_str)
                    break
                else:
                    print(COLOR_ERROR + "❌ Error: Los puntos deben ser un número entero.")
            
            while True:
                try:
                    nuevo_presupuesto = float(input("Nuevo presupuesto ($): "))
                    if nuevo_presupuesto < 0:
                        print(COLOR_ERROR + "❌ El presupuesto no puede ser negativo.")
                        continue
                    break
                except ValueError:
                    print(COLOR_ERROR + "❌ Error: Ingresá un número válido.")
            
            crud.actualizar_equipo(id_equipo, nuevos_puntos, nuevo_presupuesto)
            
        elif opcion == "4":
            # --- ELIMINAR EQUIPO ---
            print(COLOR_ENCABEZADO + "\n--- ELIMINAR EQUIPO ---")
            crud.listar_equipos()
            
            while True:
                id_str = input("\nID del equipo a eliminar: ").strip()
                if id_str.isdigit():
                    id_equipo = int(id_str)
                    break
                else:
                    print(COLOR_ERROR + "❌ Error: El ID debe ser un número entero.")
            
            # Confirmación antes de eliminar
            confirmacion = input(COLOR_ALERTA + f"⚠️ ¿Seguro que querés eliminar el equipo con ID {id_equipo}? (S/N): ").strip().upper()
            if confirmacion == "S":
                crud.eliminar_equipo(id_equipo)
            else:
                print(COLOR_ALERTA + "Operación cancelada.")
                
        elif opcion == "5":
            # --- BUSCAR EQUIPO ---
            print(COLOR_ENCABEZADO + "\n--- BUSCAR EQUIPO ---")
            busqueda = input("Ingresá el nombre o parte del nombre: ").strip()
            if busqueda:
                crud.buscar_equipo_por_nombre(busqueda)
            else:
                print(COLOR_ERROR + "❌ Tenés que ingresar algo para buscar.")
                
        elif opcion == "6":
            # --- SALIR ---
            print(COLOR_EXITO + "\n👋 ¡Gracias por usar el sistema! Aguante San Lorenzo y el Torneo de Moreno.")
            break
        else:
            print(COLOR_ERROR + "\n❌ Opción inválida. Elegí un número del 1 al 6.")

# Punto de entrada del programa
if __name__ == "__main__":
    menu_principal()