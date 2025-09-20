# backend/services/supabase_client.py
import os
import requests
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Normalizar URL: eliminar barra final si existe
SUPABASE_URL = os.getenv("SUPABASE_URL", "").rstrip("/")  # https://xxxx.supabase.co/rest/v1
SUPABASE_KEY = os.getenv("SUPABASE_KEY")  # Clave API de Supabase

HEADERS = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}",
    "Content-Type": "application/json"
}

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Faltan las credenciales de Supabase en .env")


def _handle_response(response):
    """
    Maneja la respuesta de PostgREST: intenta parsear JSON
    y devuelve dict vacío si la respuesta no tiene contenido.
    """
    try:
        if response.text:
            return response.json()
        return {}  # respuesta vacía pero HTTP 2xx
    except ValueError:
        return {"warning": "Respuesta no JSON", "text": response.text}


# Función genérica para hacer GET
def get_table(table_name, filters=""):
    url = f"{SUPABASE_URL}/{table_name}"
    if filters:
        url += f"?{filters}"
    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()
    return _handle_response(response)


# Función genérica para hacer INSERT
def insert_table(table_name, data):
    url = f"{SUPABASE_URL}/{table_name}"
    response = requests.post(url, headers=HEADERS, json=data)
    response.raise_for_status()
    return _handle_response(response)


# Función genérica para UPDATE
def update_table(table_name, data, filters):
    url = f"{SUPABASE_URL}/{table_name}"
    if filters:
        url += f"?{filters}"
    response = requests.patch(url, headers=HEADERS, json=data)
    response.raise_for_status()
    return _handle_response(response)


# Función genérica para DELETE
def delete_table(table_name, filters):
    url = f"{SUPABASE_URL}/{table_name}"
    if filters:
        url += f"?{filters}"
    response = requests.delete(url, headers=HEADERS)
    response.raise_for_status()
    return _handle_response(response)
