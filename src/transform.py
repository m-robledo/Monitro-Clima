import datetime

def transformar_clima(datos_crudos):
    # Verificamos que los datos existan (Robustez)
    if datos_crudos is None:
        return None
    
    try:
        # 1. Extraer los datos navegando el diccionario
        nombre_ciudad = datos_crudos.get('name')
        temperatura = datos_crudos['main']['temp']
        humedad = datos_crudos['main']['humidity']
        fecha_unix = datos_crudos.get('dt')
        
        # 2. Transformar la fecha (Conversión de tipo)
        fecha_obj = datetime.datetime.fromtimestamp(fecha_unix)
        fecha_legible = fecha_obj.strftime('%Y-%m-%d %H:%M:%S')
        
        # 3. Empaquetar todo en un diccionario limpio
        datos_listos = {
            'ciudad': nombre_ciudad,
            'temperatura': temperatura,
            'humedad': humedad,
            'fecha': fecha_legible
        }
        
        return datos_listos

    except KeyError as e:
        print(f"Error: No se encontró la llave {e} en los datos crudos.")
        return None
