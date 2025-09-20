from flask import Flask

def create_app():
    app = Flask(
        __name__,
        template_folder="templates",  # carpeta de HTML
        static_folder="assets"        # carpeta de CSS/JS/imagenes
    )
    
    app.config['SECRET_KEY'] = "lakatrina"

    # Registrar rutas de páginas
    from routes.page_routes import page_bp
    app.register_blueprint(page_bp)

    # Registrar rutas de autenticación
    from routes.auth_routes import auth_bp
    app.register_blueprint(auth_bp)  # <--- Esto hacía falta

    return app
