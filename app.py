"""Punto de entrada de la aplicación Flask: Presupuestador de Armado de PC."""

from flask import Flask

from controllers.componentes import componentes_bp
from controllers.resumen import resumen_bp
from models.datos import inicializar_bd

app = Flask(__name__)
app.secret_key = "presupuestador-pc-local"

inicializar_bd()
app.register_blueprint(resumen_bp)
app.register_blueprint(componentes_bp)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
