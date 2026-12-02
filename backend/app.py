
from flask import Flask, jsonify, redirect, url_for, render_template
from flask_wtf.csrf import CSRFProtect

from backend.config import SECRET_KEY, DEBUG, DATA_DIR, BACKUP_DIR
from backend.utils.json_manager import write_json
from backend.routes.auth import auth_bp, login_required


app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static"
)

app.config["SECRET_KEY"] = SECRET_KEY
app.config["DEBUG"] = DEBUG

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=False
)

csrf = CSRFProtect(app)

app.register_blueprint(auth_bp)


def initialize_system():

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)

    json_files = {
        "users.json": [],
        "rooms.json": [],
        "reservations.json": [],
        "clients.json": [],
        "notifications.json": []
    }

    for filename, default_data in json_files.items():

        file_path = DATA_DIR / filename

        if not file_path.exists():
            write_json(file_path, default_data)


@app.route("/")
def home():
    return redirect(url_for("auth.login"))


@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "success",
        "system": "Ocean Pearl",
        "message": "Servidor funcionando correctamente"
    })


if __name__ == "__main__":

    initialize_system()

    app.run(
        debug=DEBUG,
        host="127.0.0.1",
        port=5000
    )
