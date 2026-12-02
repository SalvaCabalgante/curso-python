======================================================================
  TRABAJO FINAL INTEGRADOR (TFI) - CURSO DE PYTHON
  SISTEMA DE GESTIÓN - TORNEO FICTICIO DE MORENO
  Alumno: BOGADO CABALGANTE, Saúl Salvador
  Año: 2026
  Cuatrimestre: 2°
======================================================================

1. PROPÓSITO DE LA APLICACIÓN
----------------------------------------------------------------------
Este sistema fue desarrollado como Trabajo Final Integrador del curso de 
Python. Consiste en una aplicación de gestión (CRUD) para administrar 
los equipos del Torneo Ficticio de Moreno. Permite dar de alta equipos, 
asignarles un presupuesto, actualizar sus puntos y eliminarlos del sistema.

El gran valor del proyecto radica en su arquitectura modular y en el uso 
de una base de datos relacional (SQLite) para garantizar la persistencia 
de los datos a través del tiempo, evitando la pérdida de información 
al cerrar el programa.

2. REQUISITOS Y LIBRERÍAS
----------------------------------------------------------------------
- Python 3.x (probado en Termux y Pydroid 3)
- SQLite3 (Incluido por defecto en Python)
- Colorama (Para estilos y colores en consola. Instalar con: pip install colorama)
- Tkinter (Incluido en Python. Requerido solo si se desea usar la interfaz gráfica).

3. ESTRUCTURA DEL PROYECTO
----------------------------------------------------------------------
El código está modularizado respetando las buenas prácticas, separando 
las responsabilidades en distintos archivos .py:

- database.py       : Módulo de conexión. Crea la base de datos "torneo_moreno.db"
                      y define la estructura de la tabla "equipos".
- crud.py (o gestion_equipos_TFI.py) : Módulo con la lógica de negocio. 
                      Contiene las funciones para interactuar con SQLite 
                      (agregar, listar, actualizar, eliminar y buscar).
- main.py           : Interfaz de usuario por consola. Contiene el menú 
                      interactivo con los colores temáticos.
- ventana.py        : (Opcional) Interfaz Gráfica de Usuario (GUI) utilizando 
                      la librería Tkinter, con formularios y botones.
- README.txt        : Este archivo de documentación.
- .gitignore        : Archivo de configuración de Git para excluir la base de datos.

4. FUNCIONALIDADES IMPLEMENTADAS (CRUD)
----------------------------------------------------------------------
- CREATE (Alta): Inserción de nuevos equipos con validación de datos 
  (presupuesto numérico y positivo, nombre único para evitar duplicados).
- READ (Consulta): Listado completo de los equipos en una tabla formateada, 
  con colores alternados y formateo de moneda.
- UPDATE (Actualización): Modificación de los puntos y el presupuesto 
  de un equipo específico mediante su ID.
- DELETE (Baja): Eliminación de un equipo, solicitando confirmación (S/N) 
  previa para evitar borrados accidentales.
- BÚSQUEDA: Función extra que permite buscar equipos por coincidencia 
  parcial del nombre usando la cláusula SQL "LIKE".

5. INSTRUCCIONES DE EJECUCIÓN
----------------------------------------------------------------------
1. Abrir una terminal (Termux, Pydroid 3 o Consola de Windows).
2. Instalar la librería colorama: 
   > pip install colorama
3. (Opcional) Si se desea cargar equipos de prueba iniciales, ejecutar:
   > python gestion_eq_db_prueba.py
4. Para iniciar el sistema principal por consola:
   > python main.py
5. Para abrir la interfaz gráfica (si se está en un entorno con entorno gráfico):
   > python ventana.py

* NOTA: Al iniciar "main.py", el programa creará automáticamente el archivo 
"torneo_moreno.db" en la misma carpeta si es que no existe.

6. EJEMPLOS DE USO (CONSOLA)
----------------------------------------------------------------------
Al ejecutar "python main.py", se desplegará el siguiente menú con los 
colores institucionales (Azul y Rojo):

=======================================================
   ⚽ SISTEMA DE GESTIÓN - TORNEO MORENO ⚽
   Desarrollado para el TFI de Python
=======================================================

--- MENÚ DE OPCIONES ---
1. Agregar nuevo equipo
2. Listar todos los equipos
3. Actualizar puntos y presupuesto
4. Eliminar un equipo
5. Buscar equipo por nombre
6. Salir del sistema
-------------------------------------------------------

Ejemplo de listado (Opción 2):
ID   | Nombre                 | Circ. | Zona  | Pts  | Presupuesto
-----------------------------------------------------------------------
1    | Col. Jesús de Nazareth | C0    | A     | 30   | $50.000,00
2    | Paso del Rey           | C6    | A     | 27   | $45.000,00

======================================================================
  - Proyecto desarrollado con pasión por el barro y la programación -
  ¡Aguante San Lorenzo y el Torneo de Moreno!
======================================================================