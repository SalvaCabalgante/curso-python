import sqlite3
from colorama import init, Fore

init(autoreset=True)

def conectar():
    """
    Establece la conexión con la base de datos SQLite.
    
    Retorna:
        sqlite3.Connection: Objeto de conexión a la base de datos.
    """
    return sqlite3.connect("torneo_moreno.db")

def crear_tabla():
    """
    Crea la tabla 'equipos' si no existe en la base de datos.
    Define los campos: id, nombre, circuito, zona, puntos y presupuesto.
    """
    conexion = conectar()
    cursor = conexion.cursor()
    # Adaptado de la gestión: ID, Nombre, Circuito, Zona, Puntos y agregamos Presupuesto
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS equipos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE,
            circuito TEXT NOT NULL,
            zona TEXT NOT NULL,
            puntos INTEGER DEFAULT 0,
            presupuesto REAL DEFAULT 0.0
        )
    """)
    conexion.commit()
    conexion.close()