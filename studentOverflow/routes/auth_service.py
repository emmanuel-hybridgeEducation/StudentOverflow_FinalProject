# backend/services/auth_service.py
from supabase_client import insert_table, get_table
import uuid
import hashlib

def signup_user(username, email, password):
    try:
        user_id = str(uuid.uuid4())

        # Hashear la contraseña antes de guardar
        password_hash = hashlib.sha256(password.encode()).hexdigest()

        data = {
            "id": user_id,
            "username": username,
            "email": email,
            "password": password_hash
        }

        result = insert_table("users", data)
        return {"status": "success", "data": result}

    except Exception as e:
        return {"status": "error", "message": str(e)}


def login_user(email, password):
    try:
        # Hashear la contraseña que el usuario envía
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        
        users = get_table("users", f"email=eq.{email}&password=eq.{password_hash}")
        if users:
            return {"status": "success", "user": users[0]}
        else:
            return {"status": "error", "message": "Email o contraseña incorrecta"}
    except Exception as e:
        return {"status": "error", "message": str(e)}


def get_users():
    return get_table("users")
