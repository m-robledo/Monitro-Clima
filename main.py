from src.extract import extraer_clima
from src.transform import transformar_clima
from src.load import crear_tabla, cargar_datos

def run_pipeline():
    print("--- Iniciando Monitor de Clima ---")
    
    # 0. PREPARAR DB
    crear_tabla()
    
    # 1. EXTRACCIÓN
    ciudad = "San Francisco"
    print(f"Extrayendo datos para: {ciudad}...")
    datos_crudos = extraer_clima(ciudad)
    
    if datos_crudos is None:
        print("Error en la extracción. Abortando.")
        return

    # 2. TRANSFORMACIÓN
    print("Transformando datos...")
    datos_limpios = transformar_clima(datos_crudos)
    
    if datos_limpios is None:
        print("Error en la transformación. Abortando.")
        return

    # 3. CARGA (Aquí estaba el error)
    print(f"Enviando a cargar: {datos_limpios}")
    cargar_datos(datos_limpios) # Ejecución correcta de la función

    # 4. VERIFICACIÓN FINAL
    print("\n¡Éxito! El proceso ETL terminó correctamente.")

if __name__ == "__main__":
    run_pipeline()