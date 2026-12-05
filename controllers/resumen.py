"""Controlador de rutas para el resumen del presupuesto, balance y consumo del PC (/)."""

from flask import Blueprint, render_template

from models.datos import listar_componentes, obtener_configuracion
from models.reglas import calcular_resumen_consumo, calcular_resumen_presupuesto

resumen_bp = Blueprint("resumen", __name__)


@resumen_bp.route("/", methods=["GET"])
def ver_resumen():
    """Muestra el resumen del presupuesto, el balance por grupo y el consumo eléctrico."""
    configuracion = obtener_configuracion()
    componentes = listar_componentes()
    resumen = calcular_resumen_presupuesto(configuracion, componentes)
    consumo = calcular_resumen_consumo(configuracion, componentes)

    return render_template(
        "resumen.html",
        resumen=resumen,
        consumo=consumo,
        pagina_activa="resumen",
    )
