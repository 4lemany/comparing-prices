import requests
import json
import re
import time 


# ---------------------------------------------------------
# 1. BÚSQUEDA RECURSIVA UNIVERSAL (JUST EAT Y MERCADONA)
# ---------------------------------------------------------
def buscar_productos_recursivo(data, lista_resultados, nombre_heredado="", origen="Desconocido"):
    """Navega por cualquier JSON y normaliza las etiquetas de distintas APIs"""
    if isinstance(data, dict):
        llaves_minusculas = {str(k).lower(): v for k, v in data.items()}
        
        nombre_actual = nombre_heredado
        
        if "name" in llaves_minusculas or "display_name" in llaves_minusculas:
            posible_nombre = llaves_minusculas.get("name") or llaves_minusculas.get("display_name")
            if posible_nombre and isinstance(posible_nombre, str) and posible_nombre.strip() != "":
                nombre_actual = posible_nombre.strip()
        
        if "baseprice" in llaves_minusculas or "price" in llaves_minusculas or "unit_price" in llaves_minusculas:
            precio = llaves_minusculas.get("baseprice") or llaves_minusculas.get("price") or llaves_minusculas.get("unit_price")
            
            if precio is not None and nombre_actual: 
                lista_resultados.append({
                    "producto": nombre_actual,
                    "precio": float(precio),
                    "supermercado": origen
                })
                
        for valor in data.values():
            buscar_productos_recursivo(valor, lista_resultados, nombre_actual, origen)
            
    elif isinstance(data, list):
        for item in data:
            buscar_productos_recursivo(item, lista_resultados, nombre_heredado, origen)

# ---------------------------------------------------------
# 2. SCRAPER DE JUST EAT
# ---------------------------------------------------------
def extraer_justeat():
    print("🚀 Extrayendo datos de Just Eat (Dia)...")
    print("🛒 Escaneando pasillo: catalogo-completo...")
    
    url = 'https://menu-globalmenucdn.justeat-int.com/supermercado-dia---avda-loest-valencia_es_items.json'
    headers = { 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)' }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        datos = response.json()
        
        lista_final = []
        buscar_productos_recursivo(datos, lista_final, origen="Dia (Just Eat)")
        
        lista_sin_duplicados = [dict(t) for t in {tuple(d.items()) for d in lista_final}]
        return lista_sin_duplicados
    except Exception as e:
        print(f"❌ Error en Just Eat: {e}")
        return []

# ---------------------------------------------------------
# 3. SCRAPER DE MERCADONA
# ---------------------------------------------------------
def extraer_mercadona():
    print("🚀 Extrayendo datos de Mercadona...")
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
        'Cookie': '__mo_ca={"thirdParty":true,"necessary":true,"version":1}; __mo_da={"warehouse":"vlc1","postalCode":"46018"};'
    }

    categorias_mercadona = [112, 115, 117]
    lista_final = []

    for cat in categorias_mercadona:
        print(f"🛒 Escaneando pasillo ID: {cat}...")
        url = f'https://tienda.mercadona.es/api/categories/{cat}/?lang=es&wh=vlc1'
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            datos = response.json()
            buscar_productos_recursivo(datos, lista_final, origen="Mercadona")
            time.sleep(1) 
        except Exception as e:
            print(f"❌ Error en Mercadona pasillo {cat}: {e}")

    lista_sin_duplicados = [dict(t) for t in {tuple(d.items()) for d in lista_final}]
    return lista_sin_duplicados

# ---------------------------------------------------------
# 4. ORQUESTADOR PRINCIPAL
# ---------------------------------------------------------
if __name__ == "__main__":
    print("\n=== INICIANDO MULTISCRAPER LOWESTPRICE ===")
       
    datos_justeat = extraer_justeat()
    print(f"✅ Just Eat: {len(datos_justeat)} productos extraídos.\n")
    
    datos_mercadona = extraer_mercadona()
    print(f"✅ Mercadona: {len(datos_mercadona)} productos extraídos.\n")
    
    catalogo_total = datos_justeat + datos_mercadona
    print(f"📊 Total en base de datos: {len(catalogo_total)} productos unificados.\n")
    
    if catalogo_total:
        print("Muestra de datos normalizados:")
        print(catalogo_total[:3]) 
        print(catalogo_total[-3:])