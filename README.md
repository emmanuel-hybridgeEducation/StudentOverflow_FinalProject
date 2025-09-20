# StudentOverflow 🚀

**StudentOverflow** es una plataforma web tipo foro de preguntas y respuestas para estudiantes.  
Permite a los usuarios registrarse, iniciar sesión, publicar preguntas, responder a las de otros usuarios y visualizar su perfil.  

Está desarrollada en **Python (Flask)** y utiliza **Supabase** como backend de base de datos.

---

## ✨ Características principales
- Registro y autenticación de usuarios.
- Publicación de nuevas preguntas.
- Listado de preguntas recientes.
- Vista individual de cada pregunta.
- Respuestas asociadas a cada pregunta.
- Perfil de usuario.
- Sesiones con autenticación.
- Integración con Supabase para persistencia de datos.

---

## 📂 Estructura del proyecto

```
finalProject/
│── studentOverFlow/
│   ├── routes/              # Rutas Flask (auth, pages, etc.)
│   │   ├── auth_routes.py
│   │   ├── auth_service.py
│   │   └── page_routes.py
│   ├── templates/           # Vistas HTML con TailwindCSS
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── signup.html
│   │   ├── home.html
│   │   ├── profile.html
│   │   ├── new_question.html
│   │   └── question.html
│   ├── supabase_client.py   # Conexión a Supabase
│   ├── config.py            # Configuración del proyecto
│   ├── server.py            # Creación de la app Flask
│   ├── main.py              # Punto de entrada de la aplicación
│   └── requirements.txt     # Librerías necesarias
│
│── entorno_back_end/        # Entorno virtual de Python
│── .env                     # Variables de entorno (Supabase URL, API Key, etc.)
│── README.md                # Este archivo
```

---

## ⚙️ Instalación y ejecución

### 1️⃣ Clonar el repositorio
```bash
git clone https://github.com/emmanuel-hybridgeEducation/StudentOverflow_FinalProject
cd studentOverflow
```

### 2️⃣ Activar el entorno virtual
Dentro de la carpeta del proyecto encontrarás el entorno `entorno_back_end`.  
Para activarlo:

```bash
.\entorno_back_end\Scriptsctivate
```

### 3️⃣ Instalar dependencias
Con el entorno activado, instala todas las librerías necesarias con:

```bash
pip install -r requirements.txt
```

### 4️⃣ Ejecutar la aplicación
Desde **VSCode** o terminal (con el entorno activado):

```bash
python.exe main.py
```

Esto levantará el servidor en tu máquina local.

### 5️⃣ Abrir en el navegador
Abre la URL:

```
http://127.0.0.1:5000/
```

---

## 🔑 Uso de la aplicación

### Página de inicio
Al entrar encontrarás dos opciones:
- **Login** (para usuarios existentes).
- **Register** (para crear una nueva cuenta).

### Registro de usuario
Se solicitarán los siguientes campos:
- `username`
- `email`
- `password`
- `confirm password`

### Funcionalidades después del login
- Ver y navegar por **preguntas recientes**.
- Crear una nueva pregunta.
- Ver una pregunta individual y sus respuestas.
- Responder a preguntas.
- Acceder a tu perfil.
- Cerrar sesión.

---

## 🛠️ Tecnologías utilizadas
- **Python 3.11+**
- **Flask**
- **Supabase** (Base de datos Postgres y autenticación)
- **TailwindCSS** (para el diseño responsivo)
- **Jinja2** (motor de plantillas)


---

## 👨‍💻 Autor
Proyecto desarrollado por **Jesús Emmanuel Morfín Olmos**  
📌 Repositorio: [GitHub](https://github.com/emmanuel-hybridgeEducation/)
