# ======================================================================
#  GENERADOR DE BASE DE DATOS DE PRUEBA
#  Carga equipos reales del Torneo de Moreno en SQLite
# ======================================================================

import sqlite3

def generar_datos():
    conexion = sqlite3.connect("torneo_moreno.db")
    cursor = conexion.cursor()

    # Crear tabla (usando la misma estructura que database.py)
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

    # Equipos reales del torneo (los que recuerdo de los JSON que me pasaste)
    equipos = [
        # (nombre, circuito, zona, puntos, presupuesto)
        ("Col. Jesús de Nazareth", "C0", "A", 30, 50000.0),
        ("Paso del Rey", "C6", "A", 27, 45000.0),
        ("Las Glorias", "C4", "A", 17, 35000.0),
        ("Parque Guemes", "C2", "A", 24, 40000.0),
        ("Escuela Primaria 65", "C8", "B", 22, 30000.0),
        ("Moreno 2000", "C5", "B", 20, 42000.0),
        ("Carrefour", "C6", "A", 17, 38000.0),
        ("Irigoin", "C8", "A", 18, 25000.0),
        ("Pfizer", "C7", "A", 15, 60000.0),
        ("El Ensueño", "C3", "A", 17, 33000.0),
        ("Col. San Juan Bautista", "C6", "B", 18, 28000.0),
        ("Barrio Mariano Moreno", "C0", "C", 16, 20000.0),
        ("ENET N° 2", "C5", "B", 12, 22000.0),
        ("Escuela Primaria 12", "C1", "B", 16, 27000.0),
        ("Los Troncos (Grl. Rod.)", "C3", "B", 18, 31000.0),
    ]

    # Insertar los equipos evitando duplicados si ya existen
    for eq in equipos:
        try:
            cursor.execute(
                "INSERT INTO equipos (nombre, circuito, zona, puntos, presupuesto) VALUES (?, ?, ?, ?, ?)",
                eq
            )
        except sqlite3.IntegrityError:
            print(f"El equipo '{eq[0]}' ya existe en la base de datos.")

    conexion.commit()
    conexion.close()
    print("✅ Base de datos 'torneo_moreno.db' generada con equipos de prueba.")

if __name__ == "__main__":
    generar_datos()