# ======================================================================
#  MÓDULO CRUD - SISTEMA DE GESTIÓN TORNEO MORENO
#  Lógica de base de datos con SQLite y colores de San Lorenzo
# ======================================================================

import sqlite3
from colorama import init, Fore, Style
import database

# Inicializar colorama para que los colores funcionen en Windows/Linux/Android
init(autoreset=True)

# Colores temáticos del Ciclón (Bordó/Rojo y Azul)
COLOR_EXITO = Fore.GREEN + Style.BRIGHT
COLOR_ERROR = Fore.RED + Style.BRIGHT     # Bordó/Ciclón
COLOR_INFO = Fore.BLUE + Style.BRIGHT     # Azul/Ciclón
COLOR_ALERTA = Fore.YELLOW + Style.BRIGHT

def agregar_equipo(nombre, circuito, zona, presupuesto):
    """
    Inserta un nuevo equipo en la base de datos.
    
    Parámetros:
        nombre (str): Nombre del equipo (debe ser único).
        circuito (str): Código del circuito (ej. 'C0', 'C10').
        zona (str): Zona a la que pertenece (ej. 'A', 'B').
        presupuesto (float): Presupuesto asignado al equipo.
        
    Retorna:
        None. Imprime el resultado en consola.
    """
    conexion = None
    try:
        conexion = database.conectar()
        cursor = conexion.cursor()
        
        # Consulta parametrizada (?) para evitar inyección SQL
        cursor.execute(
            "INSERT INTO equipos (nombre, circuito, zona, presupuesto) VALUES (?, ?, ?, ?)",
            (nombre, circuito, zona, presupuesto)
        )
        conexion.commit()
        print(COLOR_EXITO + f"✅ ¡Equipo '{nombre}' agregado con éxito al torneo!")
        
    except sqlite3.IntegrityError:
        # Error si el nombre del equipo ya existe (por el UNIQUE en la tabla)
        print(COLOR_ERROR + f"❌ Error: El equipo '{nombre}' ya está registrado. ¡No se puede duplicar!")
    except sqlite3.Error as e:
        print(COLOR_ERROR + f"❌ Error de base de datos: {e}")
    except Exception as e:
        print(COLOR_ERROR + f"❌ Error inesperado: {e}")
    finally:
        if conexion:
            conexion.close()


def listar_equipos():
    """
    Consulta y muestra por consola todos los equipos registrados.
    Imprime una tabla formateada con los datos de cada equipo.
    
    Retorna:
        None.
    """
    conexion = None
    try:
        conexion = database.conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT id, nombre, circuito, zona, puntos, presupuesto FROM equipos")
        equipos = cursor.fetchall()
        
        if not equipos:
            print(COLOR_ALERTA + "⚠️ No hay equipos registrados en el sistema todavía.")
            return

        print(COLOR_INFO + "\n" + "=" * 75)
        print(COLOR_INFO + "   LISTADO DE EQUIPOS - TORNEO FICTICIO DE MORENO")
        print(COLOR_INFO + "=" * 75)
        # Cabecera con los colores de San Lorenzo
        print(f"{COLOR_ERROR}{'ID':<4} | {'Nombre':<22} | {'Circ.':<6} | {'Zona':<5} | {'Pts':<4} | {'Presupuesto':<12}{Style.RESET_ALL}")
        print("-" * 75)
        
        for eq in equipos:
            # Formatear el presupuesto con separador de miles y dos decimales
            presupuesto_formateado = f"${eq[5]:,.2f}".replace(",", ".")
            # Alternar colores para que parezca la camiseta del Ciclón
            color_fila = COLOR_INFO if eq[0] % 2 == 0 else COLOR_ERROR
            
            print(f"{color_fila}{eq[0]:<4} | {eq[1]:<22} | {eq[2]:<6} | {eq[3]:<5} | {eq[4]:<4} | {presupuesto_formateado:<12}{Style.RESET_ALL}")
            
        print("-" * 75)
        print(COLOR_INFO + f"Total de equipos: {len(equipos)}\n")
        
    except sqlite3.Error as e:
        print(COLOR_ERROR + f"❌ Error al leer la base de datos: {e}")
    finally:
        if conexion:
            conexion.close()


def actualizar_equipo(id_equipo, nuevos_puntos, nuevo_presupuesto):
    """
    Actualiza los puntos y el presupuesto de un equipo existente.
    
    Parámetros:
        id_equipo (int): ID del equipo a modificar.
        nuevos_puntos (int): Cantidad de puntos a asignar.
        nuevo_presupuesto (float): Nuevo presupuesto asignado.
        
    Retorna:
        None.
    """
    conexion = None
    try:
        conexion = database.conectar()
        cursor = conexion.cursor()
        
        cursor.execute(
            "UPDATE equipos SET puntos = ?, presupuesto = ? WHERE id = ?",
            (nuevos_puntos, nuevo_presupuesto, id_equipo)
        )
        conexion.commit()
        
        # cursor.rowcount nos dice si realmente se modificó alguna fila
        if cursor.rowcount > 0:
            print(COLOR_EXITO + f"✅ Equipo con ID {id_equipo} actualizado correctamente.")
        else:
            print(COLOR_ALERTA + f"⚠️ No se encontró ningún equipo con el ID {id_equipo}.")
            
    except sqlite3.Error as e:
        print(COLOR_ERROR + f"❌ Error al actualizar: {e}")
    finally:
        if conexion:
            conexion.close()


def eliminar_equipo(id_equipo):
    """
    Elimina un equipo de la base de datos según su ID.
    
    Parámetros:
        id_equipo (int): ID del equipo a eliminar.
        
    Retorna:
        None.
    """
    conexion = None
    try:
        conexion = database.conectar()
        cursor = conexion.cursor()
        
        cursor.execute("DELETE FROM equipos WHERE id = ?", (id_equipo,))
        conexion.commit()
        
        if cursor.rowcount > 0:
            print(COLOR_EXITO + f"✅ Equipo con ID {id_equipo} eliminado del torneo.")
        else:
            print(COLOR_ALERTA + f"⚠️ No se encontró ningún equipo con el ID {id_equipo}.")
            
    except sqlite3.Error as e:
        print(COLOR_ERROR + f"❌ Error al eliminar: {e}")
    finally:
        if conexion:
            conexion.close()


def buscar_equipo_por_nombre(nombre):
    """
    Busca un equipo por su nombre (búsqueda parcial) y muestra los resultados.
    Ideal para cuando el usuario no se acuerda del ID.
    
    Parámetros:
        nombre (str): Texto a buscar en el nombre del equipo.
    """
    conexion = None
    try:
        conexion = database.conectar()
        cursor = conexion.cursor()
        
        # Usamos LIKE con el comodín % para buscar coincidencias parciales
        cursor.execute("SELECT id, nombre, circuito, zona, puntos FROM equipos WHERE nombre LIKE ?", (f"%{nombre}%",))
        resultados = cursor.fetchall()
        
        if resultados:
            print(COLOR_INFO + f"\n🔍 Resultados encontrados para '{nombre}':")
            for eq in resultados:
                print(f"  ID: {eq[0]} | {eq[1]} | Circ: {eq[2]} | Zona: {eq[3]} | Pts: {eq[4]}")
        else:
            print(COLOR_ALERTA + f"⚠️ No se encontraron equipos que coincidan con '{nombre}'.")
            
    except sqlite3.Error as e:
        print(COLOR_ERROR + f"❌ Error en la búsqueda: {e}")
    finally:
        if conexion:
            conexion.close()