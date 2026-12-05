# Reporte de QA · Historia 1 (Presupuesto total y gestión de componentes)

Revisión realizada contra `SPEC.md` y `AGENTS.md` mediante inspección de todos los archivos de la aplicación y pruebas automatizadas sobre Flask y SQLite (`datos.db`).

## Criterios de aceptación (Historia 1)

- **1.1** | **CUMPLE** | **Evidencia:** `models/datos.py` (`inicializar_bd`, `obtener_configuracion`, `guardar_configuracion`), `models/reglas.py` (`validar_configuracion`, `formatear_cop`, `preparar_configuracion_vista`), `controllers/componentes.py` (`guardar_configuracion_ruta`, líneas 49–62) y `templates/componentes.html` (líneas 13–56); comprobado además en ejecución guardando `5500000` y `750` (y `0`). | **Pasos en navegador:** 1) Ejecuta `python app.py` y abre `http://localhost:5000` (redirige a `/componentes`). 2) En "Configuración general del armado", escribe `5500000` en Presupuesto total (COP) y `750` en Capacidad de fuente (W). 3) Haz clic en **Guardar configuración** y verifica el aviso verde de confirmación junto a `$ 5.500.000` y `750 W`. 4) Cierra `python app.py`, vuelve a arrancarlo y recarga `/componentes` para confirmar que los valores siguen guardados.
- **1.2** | **CUMPLE** | **Evidencia:** `models/datos.py` (`listar_componentes`, `obtener_componente`, `agregar_componente`, `actualizar_componente`, `eliminar_componente`), `models/reglas.py` (`CATEGORIAS_VALIDAS` líneas 8–17, `validar_componente` líneas 104–114 con `consumo = 0` automático para `"Fuente de poder"`, `preparar_componentes_vista`), `controllers/componentes.py` (líneas 25–46 y 65–147) y `templates/componentes.html` (líneas 58–192); comprobado en ejecución con las 8 categorías, dos módulos de RAM repetidos, edición y eliminación. | **Pasos en navegador:** 1) En "Agregar componente", ingresa `AMD Ryzen 5 7600X`, categoría `CPU`, precio `980000`, consumo `105` y haz clic en **Guardar**. 2) Agrega dos piezas de categoría `RAM` y comprueba que ambas aparecen en la lista. 3) Agrega una pieza en categoría `Fuente de poder` con precio `520000` y consumo `850` (o vacío) y verifica que se muestre con `0 W`. 4) Haz clic en **Editar** en una pieza, cambia su precio, pulsa **Guardar cambios** y comprueba el cambio. 5) Haz clic en **Eliminar** en una pieza y verifica que desaparezca de la lista.
- **1.3** | **CUMPLE** | **Evidencia:** `models/reglas.py` (`_parsear_entero` líneas 29–37, `validar_configuracion` líneas 40–73 y `validar_componente` líneas 76–135), `controllers/componentes.py` (rechaza y llama `flash(error, "error")` sin persistir en BD cuando hay error), `templates/base.html` (líneas 21–29) y `templates/componentes.html` (`novalidate` en los tres formularios, líneas 31, 61 y 107); comprobados 13 casos inválidos en ejecución sin alterar los datos guardados. | **Pasos en navegador:** 1) En "Configuración general del armado", intenta guardar presupuesto `0` o capacidad `-50` y comprueba el mensaje rojo de error sin cambiar el valor guardado. 2) En "Agregar componente", prueba dejar el nombre vacío, dejar la categoría en "Elegir", poner precio `0` o negativo, y poner consumo `-10` (incluso con `Fuente de poder`). 3) Verifica en cada intento que aparece una alerta roja clara en español y que no se agrega ninguna fila nueva a la lista.

## Revisión de reglas de `AGENTS.md`

- **Solo `models/datos.py` usa `sqlite3`:** **CUMPLE.** Búsqueda en todos los archivos de la app confirma que `import sqlite3` y las sentencias `SELECT`/`INSERT`/`UPDATE`/`DELETE` existen únicamente en `models/datos.py`, y `datos.db` se crea automáticamente al iniciar `app.py`.
- **Controladores sin SQL ni cálculos del negocio:** **CUMPLE.** `controllers/componentes.py` solo lee parámetros HTTP, delega validaciones y formateo a `models/reglas.py`, llama a `models/datos.py` para persistir y responde con `render_template` o `redirect`.
- **Plantillas sin cálculos:** **CUMPLE.** `templates/base.html` y `templates/componentes.html` únicamente imprimen variables ya calculadas y formateadas (`presupuesto_formateado`, `precio_formateado`, `consumo_w`) con condicionales de presentación.
- **Tecnología y diseño:** **CUMPLE.** `requirements.txt` contiene únicamente `flask`; cero JavaScript, cero CDN, cero ORM y cero IA; textos en español y estilos adaptables a celular en `static/estilos.css` (`@media` para `<= 720px` y `<= 680px`). *(Nota: la apariencia visual exacta en una pantalla de celular física conviene comprobarla manualmente en el navegador reduciendo el ancho de ventana.)*

## Resumen de QA (Historia 1)

- **Criterios que cumplen:** 3 de 3 (`1.1`, `1.2`, `1.3`).
- **Criterios que no cumplen:** 0 de 3.
- **Defectos encontrados (del más grave al menos grave):** Ninguno.
- **Observaciones menores (no bloqueantes):**
  1. En `templates/componentes.html` (línea 180), el enlace **Editar** lleva a `/componentes?editar=<id>` sin ancla `#formulario-componente`; funciona correctamente, aunque en celular con listas largas añadir `#formulario-componente` ayudaría a enfocar directamente el formulario de edición.
  2. La ruta `/` redirige temporalmente a `/componentes` según lo planeado para la Historia 1 en `PLAN.md`; se reemplazará por la vista de resumen en la Historia 2.

---

# Reporte de QA · Historia 2 (Resumen del presupuesto y balance con semáforo)

Revisión realizada contra `SPEC.md`, `NEGOCIO.md` y `AGENTS.md` mediante inspección del código de la app y pruebas automatizadas sobre Flask y SQLite.

## Criterios de aceptación (Historia 2)

- **2.1** | **CUMPLE** | **Evidencia:** `models/reglas.py` (`calcular_resumen_presupuesto`, líneas 250–258 y 350–393), `controllers/resumen.py` (`ver_resumen`, líneas 11–22), `app.py` (línea 13) y `templates/resumen.html` (líneas 14–27 y 44–64); comprobado en ejecución con el ejemplo de `NEGOCIO.md` (`$ 5.500.000`, `$ 5.300.000`, `$ 200.000`, `96,4 %` amarillo), caso verde (`< 85 %` sin alertas), caso exacto `100 %` (amarillo) y exceso `> 100 %` (`- $ 100.000`, rojo y `.cifra-negativa`). | **Pasos en navegador:** 1) Arranca `python app.py` y ve a `/componentes`; configura presupuesto `5500000` y agrega piezas que sumen menos del `85 %` con balance sano (ej. CPU + Placa + RAM al 35 % y Fuente al 10 %). 2) Haz clic en **Resumen** (`/`) y verifica las 3 cifras en COP con punto de miles, el porcentaje usado y la tarjeta general en **verde**. 3) Agrega piezas hasta quedar entre `85 %` y `100 %` (ej. `$ 5.300.000`) y confirma que `/` pasa a **amarillo**. 4) Sube el costo por encima del presupuesto y confirma **rojo** y saldo negativo (`- $ ...`).
- **2.2** | **CUMPLE** | **Evidencia:** `models/reglas.py` (líneas 260–348: suma de múltiples piezas por categoría; GPU `0 %` `"Sin GPU dedicada"` en verde, `<= 40 %` verde, `40,1 % – 45 %` amarillo, `> 45 %` rojo; Bloque base `CPU + Placa madre + RAM` verde `30 % – 40 %`, amarillo `25 % – 29,9 %` y `40,1 % – 45 %`, rojo `< 25 %` o `> 45 %`; Fuente `< 8 %` rojo, `8 % – 9,9 %` amarillo, `>= 10 %` verde) y `templates/resumen.html` (líneas 66–87); todos los bordes exactos verificados en ejecución. | **Pasos en navegador:** 1) En `/componentes` con presupuesto `5500000`, registra CPU + Placa + dos módulos de RAM (entre `30 %` y `40 %`) y una Fuente de `550000` (`10 %`), sin GPU; abre `/` y verifica GPU en **verde** con `"Sin GPU dedicada"`, Bloque base en **verde** sumando los dos módulos de RAM y Fuente en **verde**. 2) Agrega una GPU de `3200000` (`> 45 %`) o reduce la fuente por debajo de `440000` (`< 8 %`); vuelve a `/` y verifica que la tarjeta correspondiente y el semáforo general cambien a **rojo**.
- **2.3** | **CUMPLE** | **Evidencia:** `models/reglas.py` (líneas 195–248, protegiendo contra división por cero cuando `presupuesto_cop <= 0` o `total_componentes == 0`, devolviendo `estado_vacio = True`, `$ 0`, `porcentaje_texto = "0"` y `mensaje_vacio`) y `templates/resumen.html` (líneas 29–42, mostrando `0 %`, el aviso visible y el enlace `.boton` hacia `url_for('componentes.ver_componentes')`); probados en ejecución los 3 subcasos (sin presupuesto ni piezas, con presupuesto sin piezas y con piezas sin presupuesto). | **Pasos en navegador:** 1) Con la base vacía (sin presupuesto ni componentes), abre `http://localhost:5000/`. 2) Comprueba que no ocurre ningún error, que se muestran `$ 0` en las cifras, `0 %`, un aviso visible indicando qué falta y el botón **Ir a configurar componentes**. 3) Haz clic en ese botón y verifica que te lleva a `/componentes`.

## Revisión de reglas de `AGENTS.md` (Historia 2)

- **Solo `models/datos.py` usa `sqlite3`:** **CUMPLE.** Comprobado por búsqueda en `app.py`, `controllers/*.py`, `models/*.py` y `templates/*.html`.
- **Controladores sin SQL ni cálculos del negocio:** **CUMPLE.** `controllers/resumen.py` (22 líneas) solo consulta `models.datos`, delega todo el cálculo a `calcular_resumen_presupuesto` en `models/reglas.py` y renderiza `resumen.html`.
- **Plantillas sin cálculos:** **CUMPLE.** `templates/resumen.html` solo imprime valores y textos precalculados (`presupuesto_formateado`, `porcentaje_texto`, `barra_porcentaje`, `estado`, `etiqueta`).
- **Alcance y diseño:** **CUMPLE.** `templates/base.html` no fue modificado; `static/estilos.css` conservó intactas las líneas 1–706 y agregó estilos solo al final (líneas 709–766); no se adelantó la tarjeta de consumo eléctrico de la Historia 3; cero JavaScript y cero CDN. *(Nota: la apariencia visual final en una pantalla de celular física queda para comprobación manual reduciendo el ancho del navegador.)*

## Resumen de QA (Historia 2)

- **Criterios que cumplen:** 3 de 3 (`2.1`, `2.2`, `2.3`).
- **Criterios que no cumplen:** 0 de 3.
- **Defectos encontrados (del más grave al menos grave):** Ninguno.
- **Observaciones menores (no bloqueantes):**
  1. En `templates/resumen.html` (línea 11 y línea 40), cuando está en estado vacío aparecen dos accesos hacia `/componentes` (el botón secundario superior `"Gestionar componentes"` y el botón principal `"Ir a configurar componentes"`). Es funcional y claro, sin infringir ningún criterio.
  2. La sección de consumo eléctrico y margen de fuente (`Historia 3`) no aparece aún en `/`, conforme a la regla de construir una historia a la vez.

---

# Reporte de QA · Historia 3 (Consumo estimado y margen de seguridad de la fuente)

Revisión realizada contra `SPEC.md`, `NEGOCIO.md` y `AGENTS.md` mediante inspección del código de la app y pruebas automatizadas sobre Flask y SQLite.

## Criterios de aceptación (Historia 3)

- **3.1** | **CUMPLE** | **Evidencia:** `models/reglas.py` (`calcular_resumen_consumo`, líneas 405–420 y 450–490, sumando `consumo_w` de todas las piezas excluyendo `"Fuente de poder"`, calculando `consumo × 1,30`, porcentaje de carga y margen en `%` y `W`), `controllers/resumen.py` (líneas 17–24) y `templates/resumen.html` (líneas 90–117); comprobado en ejecución con el ejemplo de `NEGOCIO.md` (`428 W`, recomendado `556,4 W`, fuente `850 W`, carga `50,4 %`, margen `+98,6 %` y `422 W` libres) y con piezas repetidas (`360 W`, recomendado `468 W`). | **Pasos en navegador:** 1) Arranca `python app.py` y ve a `/componentes`; configura presupuesto `5500000` y capacidad de fuente `850`. 2) Agrega piezas con vatios (ej. CPU `105 W`, GPU `245 W`, dos RAM de `5 W`) y una `Fuente de poder` (se guarda en `0 W`). 3) Abre `/` y revisa la tarjeta **Consumo y fuente de poder**: confirma la suma total en `W`, la potencia recomendada (`+30 %`) y el texto con el margen de seguridad.
- **3.2** | **CUMPLE** | **Evidencia:** `models/reglas.py` (líneas 467–489, comparación entera exacta: `capacidad < consumo` → `"rojo"` `"Fuente insuficiente"`, `capacidad * 10 < consumo * 13` → `"amarillo"` `"Margen ajustado"`, y `>=` → `"verde"` `"Margen seguro"`) y `templates/resumen.html` (línea 91 aplicando `{{ consumo.estado }}`); probadas en ejecución las fronteras exactas para `360 W` (`359 W` rojo, `360 W` y `467 W` amarillo, `468 W` verde) y para `428 W` (`427 W` rojo, `428 W` y `556 W` amarillo, `557 W` y `850 W` verde). | **Pasos en navegador:** 1) Con las piezas cargadas (ej. `360 W` totales, recomendado `468 W`), cambia la capacidad de fuente en `/componentes` a `750` y verifica en `/` tarjeta y pastilla **verdes** (`Margen seguro`). 2) Cambia la capacidad a `400` (cubre `360 W` pero menor a `468 W`) y verifica en `/` semáforo **amarillo** (`Margen ajustado`). 3) Cambia la capacidad a `300` (menor a `360 W`) y verifica en `/` semáforo **rojo** (`Fuente insuficiente`).
- **3.3** | **CUMPLE** | **Evidencia:** `models/reglas.py` (líneas 422–437, manejando `capacidad_fuente_w <= 0` o campo vacío guardado como `0 W` sin división por cero, devolviendo `consumo_total_w`, `potencia_recomendada_texto` y `aviso_sin_fuente`) y `templates/resumen.html` (líneas 96–113, mostrando consumo estimado, potencia recomendada `+30 %`, recuadro `.aviso-fuente` y enlace **Configurar fuente** hacia `/componentes`); comprobado en ejecución tanto con campo vacío como con `0 W` y con base vacía. | **Pasos en navegador:** 1) En `/componentes`, deja vacía la capacidad de la fuente (o escribe `0`) y pulsa **Guardar configuración**. 2) Abre `/` y comprueba que la tarjeta **Consumo y fuente de poder** muestra el consumo total estimado, la potencia recomendada (`+30 %`), la etiqueta **Falta capacidad de fuente** y el aviso amarillo con el botón **Configurar fuente** hacia `/componentes`.

## Revisión de reglas de `AGENTS.md` (Historia 3)

- **Solo `models/datos.py` usa `sqlite3`:** **CUMPLE.** Búsqueda verificada en todos los archivos de la app (`app.py`, `controllers/*.py`, `models/*.py`, `templates/*.html`).
- **Controladores sin SQL ni cálculos del negocio:** **CUMPLE.** `controllers/resumen.py` (24 líneas) únicamente obtiene los datos de `models.datos`, llama a `calcular_resumen_presupuesto` y `calcular_resumen_consumo` de `models.reglas` y renderiza `resumen.html`.
- **Plantillas sin cálculos:** **CUMPLE.** `templates/resumen.html` (líneas 90–117) imprime únicamente las propiedades precalculadas de `consumo` sin operaciones aritméticas ni formateo.
- **Tecnología, persistencia y diseño:** **CUMPLE.** `templates/base.html` intacto; `static/estilos.css` conservó líneas 1–766 y añadió `.aviso-fuente` responsive al final (líneas 769–803); persistencia verificada al reabrir SQLite; cero JavaScript, cero CDN, cero ORM y cero IA. *(Nota: la comprobación visual en pantalla física de celular queda para validación manual reduciendo el ancho del navegador a `<= 720 px`.)*

## Resumen de QA (Historia 3)

- **Criterios que cumplen:** 3 de 3 (`3.1`, `3.2`, `3.3`).
- **Criterios que no cumplen:** 0 de 3.
- **Defectos encontrados (del más grave al menos grave):** Ninguno.
- **Estado acumulado de la Versión 1 (`SPEC.md`):** 9 de 9 criterios de aceptación cumplen (`1.1` a `3.3`), 0 defectos abiertos y 10 de 10 tareas completadas en `PLAN.md`.
