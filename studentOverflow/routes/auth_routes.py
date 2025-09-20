# backend/routes/auth_routes.py
from flask import Blueprint, request, jsonify, session
from routes import auth_service

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/auth/signup", methods=["POST"])
def signup():
    try:
        data = request.json
        username = data.get("username")
        email = data.get("email")
        password = data.get("password")

        if not username or not email or not password:
            return jsonify({"status": "error", "message": "Faltan datos"}), 400

        return jsonify(auth_service.signup_user(username, email, password))
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@auth_bp.route("/auth/login", methods=["POST"])
def login():
    try:
        data = request.json
        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            return jsonify({"status": "error", "message": "Faltan datos"}), 400

        result = auth_service.login_user(email, password)

        if result["status"] == "success":
            # Guardar usuario en sesión
            session["user"] = result["user"]

        return jsonify(result)

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@auth_bp.route("/auth/logout", methods=["GET"])
def logout():
    session.pop("user", None)
    return jsonify({"status": "success", "message": "Sesión cerrada"})
