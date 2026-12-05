"""Reglas del negocio, formateo y validaciones del presupuestador de PC.

Este módulo no contiene SQL ni accede a SQLite.
"""

from __future__ import annotations

CATEGORIAS_VALIDAS = (
    "CPU",
    "GPU",
    "Placa madre",
    "RAM",
    "Almacenamiento",
    "Fuente de poder",
    "Gabinete",
    "Refrigeración",
)


def formatear_cop(valor: int) -> str:
    """Formatea un monto entero en pesos colombianos con punto de miles."""
    monto = int(valor)
    numero = f"{abs(monto):,}".replace(",", ".")
    if monto < 0:
        return f"- $ {numero}"
    return f"$ {numero}"


def _parsear_entero(valor_raw: str) -> int | None:
    """Convierte un texto en entero estricto o retorna None si no es válido."""
    texto = "" if valor_raw is None else str(valor_raw).strip()
    if not texto:
        return None
    sin_signo = texto[1:] if texto[0] in ("+", "-") else texto
    if not sin_signo or not sin_signo.isascii() or not sin_signo.isdigit():
        return None
    return int(texto)


def validar_configuracion(
    presupuesto_raw: str,
    capacidad_fuente_raw: str,
) -> tuple[dict | None, str | None]:
    """Valida el presupuesto total (COP > 0) y la capacidad de la fuente (W >= 0)."""
    presupuesto_texto = "" if presupuesto_raw is None else str(presupuesto_raw).strip()
    if not presupuesto_texto:
        return None, "Debes ingresar el presupuesto total en COP."

    presupuesto = _parsear_entero(presupuesto_texto)
    if presupuesto is None:
        return None, "El presupuesto total debe ser un número entero en COP."
    if presupuesto <= 0:
        return None, "El presupuesto total debe ser mayor a $ 0."

    capacidad_texto = (
        "" if capacidad_fuente_raw is None else str(capacidad_fuente_raw).strip()
    )
    if not capacidad_texto:
        capacidad = 0
    else:
        capacidad = _parsear_entero(capacidad_texto)
        if capacidad is None:
            return (
                None,
                "La capacidad de la fuente de poder debe ser un número entero en vatios (W).",
            )
        if capacidad < 0:
            return None, "La capacidad de la fuente de poder no puede ser negativa."

    return {
        "presupuesto_cop": presupuesto,
        "capacidad_fuente_w": capacidad,
    }, None


def validar_componente(
    nombre_raw: str,
    categoria_raw: str,
    precio_raw: str,
    consumo_raw: str,
) -> tuple[dict | None, str | None]:
    """Valida los datos de un componente y aplica 0 W automático a Fuente de poder."""
    nombre = "" if nombre_raw is None else str(nombre_raw).strip()
    if not nombre:
        return None, "Debes ingresar el nombre del componente."

    categoria = "" if categoria_raw is None else str(categoria_raw).strip()
    if not categoria:
        return None, "Debes seleccionar una categoría para el componente."
    if categoria not in CATEGORIAS_VALIDAS:
        return None, "La categoría seleccionada no es válida."

    precio_texto = "" if precio_raw is None else str(precio_raw).strip()
    if not precio_texto:
        return None, "Debes ingresar el precio del componente en COP."

    precio = _parsear_entero(precio_texto)
    if precio is None:
        return None, "El precio del componente debe ser un número entero en COP."
    if precio <= 0:
        return None, "El precio del componente debe ser mayor a $ 0."

    consumo_texto = "" if consumo_raw is None else str(consumo_raw).strip()
    if categoria == "Fuente de poder":
        if consumo_texto:
            consumo_ingresado = _parsear_entero(consumo_texto)
            if consumo_ingresado is None:
                return (
                    None,
                    "El consumo estimado debe ser un número entero en vatios (W).",
                )
            if consumo_ingresado < 0:
                return None, "El consumo estimado en vatios (W) no puede ser negativo."
        consumo = 0
    else:
        if not consumo_texto:
            return (
                None,
                "Debes ingresar el consumo estimado del componente en vatios (W).",
            )
        consumo = _parsear_entero(consumo_texto)
        if consumo is None:
            return (
                None,
                "El consumo estimado debe ser un número entero en vatios (W).",
            )
        if consumo < 0:
            return None, "El consumo estimado en vatios (W) no puede ser negativo."

    return {
        "nombre": nombre,
        "categoria": categoria,
        "precio_cop": precio,
        "consumo_w": consumo,
    }, None


def preparar_configuracion_vista(configuracion: dict) -> dict:
    """Prepara la configuración general para mostrarla en la plantilla sin cálculos."""
    datos = configuracion or {}
    presupuesto_cop = int(datos.get("presupuesto_cop", 0) or 0)
    capacidad_fuente_w = int(datos.get("capacidad_fuente_w", 0) or 0)
    return {
        "presupuesto_cop": presupuesto_cop,
        "capacidad_fuente_w": capacidad_fuente_w,
        "presupuesto_formateado": formatear_cop(presupuesto_cop),
        "tiene_presupuesto": presupuesto_cop > 0,
    }


def preparar_componentes_vista(componentes: list[dict]) -> list[dict]:
    """Prepara la lista de componentes con precio formateado para la vista."""
    lista_preparada = []
    for componente in componentes or []:
        precio_cop = int(componente["precio_cop"])
        consumo_w = int(componente["consumo_w"])
        lista_preparada.append(
            {
                "id": componente["id"],
                "nombre": componente["nombre"],
                "categoria": componente["categoria"],
                "precio_cop": precio_cop,
                "precio_formateado": formatear_cop(precio_cop),
                "consumo_w": consumo_w,
            }
        )
    return lista_preparada


def _formatear_porcentaje(valor: float) -> str:
    """Formatea un porcentaje a 1 decimal con coma en español y sin ',0' si es entero."""
    redondeado = round(float(valor), 1)
    if redondeado == 0:
        return "0"
    if redondeado.is_integer():
        return str(int(redondeado))
    return f"{redondeado:.1f}".replace(".", ",")


def _acotar_barra(porcentaje: float) -> float:
    """Acota un porcentaje al rango [0.0, 100.0] con 1 decimal para barras visuales."""
    return max(0.0, min(100.0, round(float(porcentaje), 1)))


def calcular_resumen_presupuesto(
    configuracion: dict,
    componentes: list[dict],
) -> dict:
    """Calcula el resumen financiero, el semáforo general y las tarjetas de balance."""
    presupuesto_cop = int((configuracion or {}).get("presupuesto_cop", 0) or 0)
    lista = componentes or []
    total_componentes = len(lista)
    costo_acumulado = sum(int(c["precio_cop"]) for c in lista)

    if presupuesto_cop <= 0 or total_componentes == 0:
        disponible_cop = (
            (presupuesto_cop - costo_acumulado) if presupuesto_cop > 0 else 0
        )
        if presupuesto_cop <= 0 and total_componentes == 0:
            mensaje_vacio = (
                "Aún no has definido tu presupuesto total ni registrado componentes. "
                "Comienza en la sección Componentes."
            )
        elif presupuesto_cop > 0 and total_componentes == 0:
            mensaje_vacio = (
                "Ya definiste tu presupuesto, pero aún no hay componentes registrados. "
                "Agrega tus piezas para ver el balance."
            )
        else:
            mensaje_vacio = (
                "Tienes componentes registrados, pero falta definir tu presupuesto total "
                "en COP para calcular el saldo y el balance."
            )

        cifras = {
            "presupuesto_formateado": (
                formatear_cop(presupuesto_cop) if presupuesto_cop > 0 else "$ 0"
            ),
            "acumulado_formateado": (
                formatear_cop(costo_acumulado) if total_componentes > 0 else "$ 0"
            ),
            "disponible_formateado": (
                formatear_cop(disponible_cop) if presupuesto_cop > 0 else "$ 0"
            ),
            "saldo_negativo": False,
        }

        semaforo_general = {
            "estado": "amarillo",
            "etiqueta": "Pendiente",
            "descripcion": mensaje_vacio,
            "porcentaje_texto": "0",
            "barra_porcentaje": 0.0,
            "marca_porcentaje": 85,
            "detalle_izquierdo": (
                f"Usado: {cifras['acumulado_formateado']} de {cifras['presupuesto_formateado']}"
            ),
            "detalle_derecho": "Referencia: menos de 85 % sin alertas",
        }

        return {
            "estado_vacio": True,
            "mensaje_vacio": mensaje_vacio,
            "total_componentes": total_componentes,
            "cifras": cifras,
            "semaforo_general": semaforo_general,
            "tarjetas_balance": [],
        }

    disponible_cop = presupuesto_cop - costo_acumulado
    pct_usado = round((costo_acumulado / presupuesto_cop) * 100, 1)

    cifras = {
        "presupuesto_formateado": formatear_cop(presupuesto_cop),
        "acumulado_formateado": formatear_cop(costo_acumulado),
        "disponible_formateado": formatear_cop(disponible_cop),
        "saldo_negativo": disponible_cop < 0,
    }

    subtotal_gpu = sum(int(c["precio_cop"]) for c in lista if c["categoria"] == "GPU")
    subtotal_base = sum(
        int(c["precio_cop"])
        for c in lista
        if c["categoria"] in ("CPU", "Placa madre", "RAM")
    )
    subtotal_fuente = sum(
        int(c["precio_cop"]) for c in lista if c["categoria"] == "Fuente de poder"
    )

    pct_gpu = round((subtotal_gpu / presupuesto_cop) * 100, 1)
    if subtotal_gpu == 0:
        estado_gpu = "verde"
        etiqueta_gpu = "Sin GPU dedicada"
    elif pct_gpu <= 40.0:
        estado_gpu = "verde"
        etiqueta_gpu = "Balanceada"
    elif pct_gpu <= 45.0:
        estado_gpu = "amarillo"
        etiqueta_gpu = "Cerca del tope"
    else:
        estado_gpu = "rojo"
        etiqueta_gpu = "Excede el 45 %"

    tarjeta_gpu = {
        "clave": "gpu",
        "titulo": "Tarjeta gráfica (GPU)",
        "estado": estado_gpu,
        "etiqueta": etiqueta_gpu,
        "porcentaje_texto": _formatear_porcentaje(pct_gpu),
        "barra_porcentaje": _acotar_barra(pct_gpu),
        "marca_porcentaje": 45,
        "monto_formateado": formatear_cop(subtotal_gpu),
        "referencia": "Referencia: hasta 45 %",
    }

    pct_base = round((subtotal_base / presupuesto_cop) * 100, 1)
    if 30.0 <= pct_base <= 40.0:
        estado_base = "verde"
        etiqueta_base = "Balanceado"
    elif (25.0 <= pct_base < 30.0) or (40.0 < pct_base <= 45.0):
        estado_base = "amarillo"
        etiqueta_base = "Fuera del ideal"
    elif pct_base < 25.0:
        estado_base = "rojo"
        etiqueta_base = "Por debajo del 25 %"
    else:
        estado_base = "rojo"
        etiqueta_base = "Excede el 45 %"

    tarjeta_base = {
        "clave": "bloque_base",
        "titulo": "Bloque base (CPU + Placa + RAM)",
        "estado": estado_base,
        "etiqueta": etiqueta_base,
        "porcentaje_texto": _formatear_porcentaje(pct_base),
        "barra_porcentaje": _acotar_barra(pct_base),
        "marca_porcentaje": 40,
        "monto_formateado": formatear_cop(subtotal_base),
        "referencia": "Referencia: 30 % – 40 %",
    }

    pct_fuente = round((subtotal_fuente / presupuesto_cop) * 100, 1)
    if subtotal_fuente == 0:
        estado_fuente = "rojo"
        etiqueta_fuente = "Falta fuente"
    elif pct_fuente < 8.0:
        estado_fuente = "rojo"
        etiqueta_fuente = "Inversión muy baja"
    elif pct_fuente < 10.0:
        estado_fuente = "amarillo"
        etiqueta_fuente = "En el mínimo"
    else:
        estado_fuente = "verde"
        etiqueta_fuente = "Adecuada"

    tarjeta_fuente = {
        "clave": "fuente",
        "titulo": "Fuente de poder",
        "estado": estado_fuente,
        "etiqueta": etiqueta_fuente,
        "porcentaje_texto": _formatear_porcentaje(pct_fuente),
        "barra_porcentaje": _acotar_barra(pct_fuente),
        "marca_porcentaje": 10,
        "monto_formateado": formatear_cop(subtotal_fuente),
        "referencia": "Referencia: mínimo 8 % – 10 %",
    }

    tarjetas_balance = [tarjeta_gpu, tarjeta_base, tarjeta_fuente]

    hay_rojo_balance = any(t["estado"] == "rojo" for t in tarjetas_balance)
    hay_amarillo_balance = any(t["estado"] == "amarillo" for t in tarjetas_balance)

    if pct_usado > 100.0 or disponible_cop < 0:
        estado_general = "rojo"
        etiqueta_general = "Presupuesto excedido"
        descripcion_general = "El costo acumulado supera tu presupuesto total."
    elif hay_rojo_balance:
        estado_general = "rojo"
        etiqueta_general = "Balance en alerta"
        descripcion_general = (
            "Una o más categorías clave están fuera del rango recomendado."
        )
    elif pct_usado >= 85.0:
        estado_general = "amarillo"
        etiqueta_general = "Cerca del límite"
        descripcion_general = (
            "Has usado entre el 85 % y el 100 % de tu presupuesto total."
        )
    elif hay_amarillo_balance:
        estado_general = "amarillo"
        etiqueta_general = "Revisar balance"
        descripcion_general = (
            "Estás dentro del presupuesto, pero conviene ajustar alguna categoría en amarillo."
        )
    else:
        estado_general = "verde"
        etiqueta_general = "Dentro del presupuesto"
        descripcion_general = (
            "Tu presupuesto y el balance entre componentes están en rango saludable."
        )

    semaforo_general = {
        "estado": estado_general,
        "etiqueta": etiqueta_general,
        "descripcion": descripcion_general,
        "porcentaje_texto": _formatear_porcentaje(pct_usado),
        "barra_porcentaje": _acotar_barra(pct_usado),
        "marca_porcentaje": 85,
        "detalle_izquierdo": (
            f"Usado: {cifras['acumulado_formateado']} de {cifras['presupuesto_formateado']}"
        ),
        "detalle_derecho": "Referencia: menos de 85 % sin alertas",
    }

    return {
        "estado_vacio": False,
        "mensaje_vacio": "",
        "total_componentes": total_componentes,
        "cifras": cifras,
        "semaforo_general": semaforo_general,
        "tarjetas_balance": tarjetas_balance,
    }


def calcular_resumen_consumo(
    configuracion: dict,
    componentes: list[dict],
) -> dict:
    """Calcula el consumo estimado en vatios, la potencia recomendada (+30 %) y el semáforo."""
    capacidad_fuente_w = int((configuracion or {}).get("capacidad_fuente_w", 0) or 0)
    lista = componentes or []
    tiene_componentes = len(lista) > 0
    consumo_total_w = sum(
        int(c["consumo_w"])
        for c in lista
        if c.get("categoria") != "Fuente de poder"
    )
    potencia_recomendada_w = round(consumo_total_w * 1.30, 1)
    potencia_recomendada_texto = _formatear_porcentaje(potencia_recomendada_w)
    tiene_fuente = capacidad_fuente_w > 0

    if not tiene_fuente:
        estado = "amarillo"
        etiqueta = "Falta capacidad de fuente"
        porcentaje_carga_texto = "0"
        barra_porcentaje = 0.0
        marca_porcentaje = None
        numero_principal = str(consumo_total_w)
        sufijo_principal = " W estimados"
        detalle_izquierdo = f"Consumo estimado: {consumo_total_w} W"
        detalle_derecho = (
            f"Recomendado con margen (+30 %): {potencia_recomendada_texto} W"
        )
        margen_resumen = ""
        aviso_sin_fuente = (
            "Falta registrar la capacidad de tu fuente de poder (W) para evaluar el margen de seguridad."
        )
    elif consumo_total_w == 0:
        estado = "verde"
        etiqueta = "Sin carga registrada"
        porcentaje_carga_texto = "0"
        barra_porcentaje = 0.0
        marca_porcentaje = None
        numero_principal = "0"
        sufijo_principal = f" W / {capacidad_fuente_w} W"
        detalle_izquierdo = "Consumo estimado: 0 W (carga: 0 %)"
        detalle_derecho = "Recomendado con margen (+30 %): 0 W"
        margen_resumen = f"Capacidad disponible en tu fuente: {capacidad_fuente_w} W."
        aviso_sin_fuente = ""
    else:
        pct_carga = round((consumo_total_w / capacidad_fuente_w) * 100, 1)
        porcentaje_carga_texto = _formatear_porcentaje(pct_carga)
        barra_porcentaje = _acotar_barra(pct_carga)
        marca_porcentaje = 77
        numero_principal = str(consumo_total_w)
        sufijo_principal = f" W / {capacidad_fuente_w} W"
        detalle_izquierdo = (
            f"Consumo estimado: {consumo_total_w} W (carga: {porcentaje_carga_texto} %)"
        )
        detalle_derecho = (
            f"Recomendado con margen (+30 %): {potencia_recomendada_texto} W"
        )
        margen_w = capacidad_fuente_w - consumo_total_w
        margen_pct = round((margen_w / consumo_total_w) * 100, 1)
        aviso_sin_fuente = ""

        if capacidad_fuente_w < consumo_total_w:
            estado = "rojo"
            etiqueta = "Fuente insuficiente"
            deficit_w = consumo_total_w - capacidad_fuente_w
            margen_resumen = (
                f"Déficit estimado: -{deficit_w} W frente al consumo. "
                f"Necesitas al menos {potencia_recomendada_texto} W para cubrir el +30 % de margen."
            )
        elif capacidad_fuente_w * 10 < consumo_total_w * 13:
            estado = "amarillo"
            etiqueta = "Margen ajustado"
            margen_pct_txt = _formatear_porcentaje(margen_pct)
            margen_resumen = (
                f"Margen actual: +{margen_pct_txt} % ({margen_w} W libres). "
                f"Cubre el consumo, pero queda debajo del +30 % recomendado ({potencia_recomendada_texto} W)."
            )
        else:
            estado = "verde"
            etiqueta = "Margen seguro"
            margen_pct_txt = _formatear_porcentaje(margen_pct)
            margen_resumen = (
                f"Margen de seguridad: +{margen_pct_txt} % ({margen_w} W libres sobre el consumo estimado)."
            )

    return {
        "consumo_total_w": consumo_total_w,
        "capacidad_fuente_w": capacidad_fuente_w,
        "tiene_fuente": tiene_fuente,
        "tiene_componentes": tiene_componentes,
        "potencia_recomendada_texto": potencia_recomendada_texto,
        "porcentaje_carga_texto": porcentaje_carga_texto,
        "barra_porcentaje": barra_porcentaje,
        "marca_porcentaje": marca_porcentaje,
        "estado": estado,
        "etiqueta": etiqueta,
        "numero_principal": numero_principal,
        "sufijo_principal": sufijo_principal,
        "detalle_izquierdo": detalle_izquierdo,
        "detalle_derecho": detalle_derecho,
        "margen_resumen": margen_resumen,
        "aviso_sin_fuente": aviso_sin_fuente,
    }
