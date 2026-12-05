"""Controlador de rutas para la gestión del presupuesto y componentes (/componentes)."""

from flask import Blueprint, flash, redirect, render_template, request, url_for

from models.datos import (
    actualizar_componente,
    agregar_componente,
    eliminar_componente,
    guardar_configuracion,
    listar_componentes,
    obtener_componente,
    obtener_configuracion,
)
from models.reglas import (
    CATEGORIAS_VALIDAS,
    preparar_componentes_vista,
    preparar_configuracion_vista,
    validar_componente,
    validar_configuracion,
)

componentes_bp = Blueprint("componentes", __name__)


@componentes_bp.route("/componentes", methods=["GET"])
def ver_componentes():
    """Muestra la configuración general, el formulario de piezas y la lista registrada."""
    editar_id = request.args.get("editar", type=int)
    componente_en_edicion = None

    if editar_id is not None:
        componente_en_edicion = obtener_componente(editar_id)
        if componente_en_edicion is None:
            flash("El componente seleccionado para editar no existe.", "error")

    configuracion = preparar_configuracion_vista(obtener_configuracion())
    componentes = preparar_componentes_vista(listar_componentes())

    return render_template(
        "componentes.html",
        configuracion=configuracion,
        componentes=componentes,
        categorias=CATEGORIAS_VALIDAS,
        componente_en_edicion=componente_en_edicion,
        pagina_activa="componentes",
    )


@componentes_bp.route("/componentes/configuracion", methods=["POST"])
def guardar_configuracion_ruta():
    """Valida y guarda el presupuesto total y la capacidad de la fuente de poder."""
    presupuesto_raw = request.form.get("presupuesto_cop", "")
    capacidad_fuente_raw = request.form.get("capacidad_fuente_w", "")

    datos, error = validar_configuracion(presupuesto_raw, capacidad_fuente_raw)
    if error:
        flash(error, "error")
    else:
        guardar_configuracion(datos["presupuesto_cop"], datos["capacidad_fuente_w"])
        flash("Configuración del armado guardada correctamente.", "ok")

    return redirect(url_for("componentes.ver_componentes"))


@componentes_bp.route("/componentes/agregar", methods=["POST"])
def agregar_componente_ruta():
    """Valida y agrega un nuevo componente a la cotización."""
    nombre_raw = request.form.get("nombre", "")
    categoria_raw = request.form.get("categoria", "")
    precio_raw = request.form.get("precio_cop", "")
    consumo_raw = request.form.get("consumo_w", "")

    datos, error = validar_componente(
        nombre_raw,
        categoria_raw,
        precio_raw,
        consumo_raw,
    )
    if error:
        flash(error, "error")
    else:
        agregar_componente(
            datos["nombre"],
            datos["categoria"],
            datos["precio_cop"],
            datos["consumo_w"],
        )
        if datos["categoria"] == "Fuente de poder":
            flash(
                "Componente agregado correctamente. Al ser Fuente de poder, su consumo se guardó en 0 W.",
                "ok",
            )
        else:
            flash("Componente agregado correctamente.", "ok")

    return redirect(url_for("componentes.ver_componentes"))


@componentes_bp.route("/componentes/<int:componente_id>/editar", methods=["POST"])
def editar_componente_ruta(componente_id):
    """Valida y actualiza un componente existente."""
    nombre_raw = request.form.get("nombre", "")
    categoria_raw = request.form.get("categoria", "")
    precio_raw = request.form.get("precio_cop", "")
    consumo_raw = request.form.get("consumo_w", "")

    datos, error = validar_componente(
        nombre_raw,
        categoria_raw,
        precio_raw,
        consumo_raw,
    )
    if error:
        flash(error, "error")
        return redirect(url_for("componentes.ver_componentes", editar=componente_id))

    actualizado = actualizar_componente(
        componente_id,
        datos["nombre"],
        datos["categoria"],
        datos["precio_cop"],
        datos["consumo_w"],
    )
    if actualizado:
        if datos["categoria"] == "Fuente de poder":
            flash(
                "Componente actualizado correctamente. Al ser Fuente de poder, su consumo se guardó en 0 W.",
                "ok",
            )
        else:
            flash("Componente actualizado correctamente.", "ok")
    else:
        flash("No se encontró el componente para actualizar.", "error")

    return redirect(url_for("componentes.ver_componentes"))


@componentes_bp.route("/componentes/<int:componente_id>/eliminar", methods=["POST"])
def eliminar_componente_ruta(componente_id):
    """Elimina un componente existente por su identificador."""
    eliminado = eliminar_componente(componente_id)
    if eliminado:
        flash("Componente eliminado correctamente.", "ok")
    else:
        flash("No se encontró el componente para eliminar.", "error")

    return redirect(url_for("componentes.ver_componentes"))
