import sqlite3
def crear_tabla():
    # Nos conectamos al archivo (si no existe, se crea solo)
    conexion = sqlite3.connect('clima_data.db')
    cursor = conexion.cursor()
    
    # Creamos la tabla con los tipos de datos correctos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reporte_clima (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ciudad TEXT,
            temperatura REAL,
            humedad REAL,
            fecha TEXT
        )
    ''')

    conexion.commit()
    conexion.close()

def cargar_datos(datos):
    if datos is None:
        print("Carga cancelada: los datos están vacíos.")
        return
        
    conexion = sqlite3.connect('clima_data.db')
    cursor = conexion.cursor()
    
    cursor.execute('''
        INSERT INTO reporte_clima (ciudad, temperatura, humedad, fecha)
        VALUES (?, ?, ?, ?)
    ''', (datos['ciudad'], datos['temperatura'], datos['humedad'], datos['fecha']))
    
    conexion.commit()  # <--- SI FALTA ESTO, LA TABLA QUEDA VACÍA
    conexion.close()
    print("¡Dato guardado con éxito!") # Agregá este print para avisarte