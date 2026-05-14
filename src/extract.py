import os
import requests  # Con S
from dotenv import load_dotenv
load_dotenv() 
def extraer_clima(ciudad):
    apiKey = os.getenv("OPENWEATHER_APIKEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?lat=-31.425&lon=-62.084&appid={apiKey}&units=metric"
    
    respuesta = requests.get(url)
    if respuesta.status_code == 200:
        return respuesta.json()
    else:
        print(f"Error: {respuesta.status_code}")
        return None

if __name__ == "__main__":
    datos = extraer_clima("San Francisco")
    print(datos)