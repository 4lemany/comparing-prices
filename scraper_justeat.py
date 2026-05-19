import requests
import json

def extraer_justeat_dia():
    # La URL directa al JSON que has cazado
    url = 'https://menu-globalmenucdn.justeat-int.com/supermercado-dia---avda-loest-valencia_es_items.json'
    
    # Al ser un GET público de un CDN, muchas veces no hacen falta ni headers complejos
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }

    print("🚀 Descargando el catálogo completo desde Just Eat...")
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status() # Lanza error si no es un 200 OK
        
        # Como ya es un JSON, Python lo convierte a diccionario directamente
        datos = response.json()
        
        # Lo guardamos en tu ordenador para que puedas inspeccionar las llaves (keys)
        with open('justeat_raw.json', 'w', encoding='utf-8') as f:
            json.dump(datos, f, ensure_ascii=False, indent=4)
            
        print("✅ ¡Caza exitosa! El catálogo entero está guardado en 'justeat_raw.json'")
        
    except Exception as e:
        print(f"❌ Error al extraer los datos: {e}")

if __name__ == '__main__':
    extraer_justeat_dia()