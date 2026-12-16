from flask import Flask
from controllers.kierowca import kierowca_bp
from controllers.dyspozytor import dyspozytor_bp

app = Flask(__name__)
app.secret_key = "roadfix-dev-secret-key"

app.register_blueprint(kierowca_bp)
app.register_blueprint(dyspozytor_bp)

if __name__ == "__main__":
    app.run(debug=True)