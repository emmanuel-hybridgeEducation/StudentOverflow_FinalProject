import os
from dotenv import load_dotenv

# Cargar archivo .env
load_dotenv()

# Credenciales Supabase
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Flask
SECRET_KEY = os.getenv("SECRET_KEY", "lakatrina")
DEBUG = True

# Validación rápida
if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Faltan las credenciales de Supabase en .env")
