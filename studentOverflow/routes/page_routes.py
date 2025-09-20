from flask import Blueprint, render_template, session, redirect, url_for, request, jsonify
from supabase_client import insert_table, get_table  # Import absoluto

page_bp = Blueprint("pages", __name__)

# Landing page
@page_bp.route("/")
def index():
    return render_template("index.html")

# Login
@page_bp.route("/login")
def login():
    if session.get("user"):
        return redirect(url_for("pages.home"))
    return render_template("login.html")

# Signup
@page_bp.route("/signup")
def signup():
    if session.get("user"):
        return redirect(url_for("pages.home"))
    return render_template("signup.html")

# Página principal (usuario logueado)
@page_bp.route("/home")
def home():
    if not session.get("user"):
        return redirect(url_for("pages.login"))

    # Traer preguntas de Supabase
    try:
        questions = get_table("questions")
        for q in questions:
            # Obtener username del autor
            user = get_table("users", f"id=eq.{q['user_id']}")
            q['username'] = user[0]['username'] if user else "Desconocido"
    except Exception as e:
        questions = []
        print("Error al obtener preguntas:", e)

    return render_template("home.html", user=session.get("user"), questions=questions)

# Perfil del usuario
@page_bp.route("/profile")
def profile():
    if not session.get("user"):
        return redirect(url_for("pages.login"))
    return render_template("profile.html", user=session.get("user"))

# Mostrar formulario de nueva pregunta
@page_bp.route("/new_question")
def new_question():
    if not session.get("user"):
        return redirect(url_for("pages.login"))
    return render_template("new_question.html", user=session.get("user"))

# Endpoint POST para crear nueva pregunta
@page_bp.route("/questions/new", methods=["POST"])
def create_question():
    if not session.get("user"):
        return jsonify({"status": "error", "message": "No autenticado"}), 401

    data = request.json
    title = data.get("title")
    body = data.get("description")
    user_id = session["user"]["id"]

    if not title or not body:
        return jsonify({"status": "error", "message": "Todos los campos son obligatorios"}), 400

    question_data = {
        "user_id": user_id,
        "title": title,
        "body": body
    }

    try:
        result = insert_table("questions", question_data)
        return jsonify({"status": "success", "data": result})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

# Vista de pregunta individual por ID
@page_bp.route("/question/<question_id>")
def question_detail(question_id):
    if not session.get("user"):
        return redirect(url_for("pages.login"))

    try:
        # Traer pregunta
        question = get_table("questions", f"id=eq.{question_id}")
        if not question:
            return "Pregunta no encontrada", 404

        # Autor de la pregunta
        user_data = get_table("users", f"id=eq.{question[0]['user_id']}")
        question[0]['username'] = user_data[0]['username'] if user_data else "Desconocido"

        # Traer respuestas
        answers = get_table("answers", f"question_id=eq.{question_id}")
        for a in answers:
            user_a = get_table("users", f"id=eq.{a['user_id']}")
            a['username'] = user_a[0]['username'] if user_a else "Desconocido"

        return render_template("question.html", question=question[0], answers=answers, user=session.get("user"))
    except Exception as e:
        return f"Error al cargar la pregunta: {str(e)}", 500

# Endpoint POST para agregar respuesta a una pregunta
@page_bp.route("/answers/new", methods=["POST"])
def create_answer():
    if not session.get("user"):
        return jsonify({"status": "error", "message": "No autenticado"}), 401

    data = request.json
    body = data.get("body")
    question_id = data.get("question_id")
    user_id = session["user"]["id"]

    if not body or not question_id:
        return jsonify({"status": "error", "message": "Todos los campos son obligatorios"}), 400

    answer_data = {
        "user_id": user_id,
        "question_id": question_id,
        "body": body
    }

    try:
        result = insert_table("answers", answer_data)
        return jsonify({"status": "success", "data": result})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
