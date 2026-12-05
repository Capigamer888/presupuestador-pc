# Plan de Construcción: Presupuestador de Armado de PC

## 1. Archivos
Estructura MVC en Python 3 + Flask + SQLite (`sqlite3`) + Jinja2, respetando la separación de capas de `AGENTS.md`:

- `requirements.txt`: Declara únicamente la dependencia `flask`.
- `app.py`: Crea la instancia `app` de Flask, configura la clave de sesión para mensajes `flash`, inicializa la base de datos (`datos.db`) al arrancar y registra los controladores.
- `models/__init__.py`: Define `models/` como paquete de Python.
- `models/datos.py`: **Único archivo que usa `sqlite3`.** Crea automáticamente `datos.db` y sus tablas si no existen, y provee funciones CRUD para la configuración del armado y los componentes.
- `models/reglas.py`: Contiene las 8 categorías válidas, el formateo de pesos colombianos (`$ 5.500.000`), las validaciones de formularios, la regla automática de `0 W` para `Fuente de poder`, los cálculos de resumen financiero, los semáforos de balance y el cálculo de consumo eléctrico con margen `+30 %`. Sin SQL.
- `controllers/__init__.py`: Define `controllers/` como paquete de Python.
- `controllers/componentes.py`: Rutas de `/componentes` para mostrar la pantalla, guardar la configuración general (presupuesto y capacidad de fuente), agregar, cargar para edición, actualizar y eliminar componentes. Sin SQL ni cálculos.
- `controllers/resumen.py`: Ruta `/` que consulta los datos a través de `models/datos.py`, solicita los indicadores y semáforos a `models/reglas.py` y renderiza la vista de inicio. Sin SQL ni cálculos.
- `templates/base.html`: Plantilla base del kit de diseño con navegación entre `/` (Resumen) y `/componentes` (Componentes) y contenedor de mensajes `flash`.
- `templates/componentes.html`: Vista de `/componentes` (extiende `base.html`) con formulario de configuración general, formulario de alta/edición de piezas y lista de componentes con acciones Editar y Eliminar.
- `templates/resumen.html`: Vista de `/` (extiende `base.html`) con las tres cifras principales en COP, semáforo general, tarjetas de balance por grupo, aviso de estado vacío y tarjeta de consumo eléctrico y margen de fuente.
- `static/estilos.css`: Hoja de estilos del kit de diseño (referencia `insumos/DISEÑO_referencia_pc.md`), con estilos responsive para computador y celular y colores `verde`, `amarillo` y `rojo`.

## 2. Datos
Base de datos local SQLite en `datos.db` con dos tablas:

1. **`configuracion`** (registro único editable con `id = 1`)
   - `id` (`INTEGER PRIMARY KEY CHECK (id = 1)`): identificador fijo del único registro.
   - `presupuesto_cop` (`INTEGER NOT NULL`): presupuesto total en COP (`0` cuando aún no se configura; `> 0` al guardar).
   - `capacidad_fuente_w` (`INTEGER NOT NULL`): potencia nominal de la fuente en vatios (`>= 0`).
   - **Ejemplo:** `id = 1`, `presupuesto_cop = 5500000`, `capacidad_fuente_w = 750`.

2. **`componentes`** (una fila por pieza; admite múltiples piezas por categoría)
   - `id` (`INTEGER PRIMARY KEY AUTOINCREMENT`): identificador único de la pieza.
   - `nombre` (`TEXT NOT NULL`): nombre o modelo del componente.
   - `categoria` (`TEXT NOT NULL`): una de las 8 categorías (`CPU`, `GPU`, `Placa madre`, `RAM`, `Almacenamiento`, `Fuente de poder`, `Gabinete`, `Refrigeración`).
   - `precio_cop` (`INTEGER NOT NULL`): precio en COP (`> 0`).
   - `consumo_w` (`INTEGER NOT NULL`): consumo estimado en vatios (`>= 0`; guardado en `0` si `categoria` es `Fuente de poder`).
   - **Ejemplo:** `id = 1`, `nombre = "AMD Ryzen 5 7600X"`, `categoria = "CPU"`, `precio_cop = 980000`, `consumo_w = 105`.

## 3. Tareas

### Historia 1: Presupuesto total y gestión de componentes (`/componentes`)
- [x] **T1** *(datos)* — Crear `models/__init__.py` y `models/datos.py` con la creación automática de `datos.db` (tablas `configuracion` y `componentes`) y las funciones para leer/actualizar configuración y listar, obtener por id, agregar, editar y eliminar componentes. *(Criterios: 1.1, 1.2)*
- [x] **T2** *(backend)* — Crear `requirements.txt` (solo `flask`) y `models/reglas.py` con las 8 categorías válidas, formato COP con punto de miles, validaciones de configuración y piezas, y asignación automática de `0 W` cuando la categoría es `Fuente de poder`. *(Criterios: 1.1, 1.2, 1.3)*
- [x] **T3** *(backend)* — Crear `app.py`, `controllers/__init__.py` y `controllers/componentes.py` con las rutas de `/componentes` (ver, guardar configuración, crear, editar y eliminar piezas con mensajes `flash`) y redirección temporal de `/` hacia `/componentes` para probar la Historia 1 de forma independiente. *(Criterios: 1.1, 1.2, 1.3)*
- [x] **T4** *(frontend)* — Configurar `templates/base.html` y `static/estilos.css` según el kit de diseño, y crear `templates/componentes.html` con formulario de configuración general, formulario de creación/edición de piezas y lista adaptable a celular con acciones Editar y Eliminar. *(Criterios: 1.1, 1.2, 1.3)*

### Historia 2: Resumen del presupuesto y balance con semáforo (`/`)
- [x] **T5** *(backend)* — Agregar en `models/reglas.py` los cálculos de costo acumulado, saldo disponible, porcentaje usado, semáforo general y tarjetas de balance (GPU con estado `"Sin GPU dedicada"` en `0 %`, bloque base `CPU + Placa madre + RAM` con sus umbrales y Fuente de poder), incluyendo el manejo seguro cuando no hay presupuesto o piezas. *(Criterios: 2.1, 2.2, 2.3)*
- [x] **T6** *(backend)* — Crear `controllers/resumen.py` con la ruta `/` y registrarla en `app.py` en lugar de la redirección temporal, enviando a la vista únicamente los datos ya calculados por el modelo. *(Criterios: 2.1, 2.2, 2.3)*
- [x] **T7** *(frontend)* — Crear `templates/resumen.html` (extiende `base.html`) mostrando las tres cifras principales en COP, el semáforo general, las tarjetas de balance por grupo con sus barras y colores, y el aviso con enlace a `/componentes` cuando faltan datos. *(Criterios: 2.1, 2.2, 2.3)*

### Historia 3: Consumo estimado y margen de seguridad de la fuente (`/`)
- [x] **T8** *(backend)* — Agregar en `models/reglas.py` el cálculo del consumo estimado total en vatios, la potencia recomendada con `+30 %` (`consumo × 1,30`), el margen respecto a `capacidad_fuente_w` y el semáforo eléctrico (`verde`, `amarillo`, `rojo`) o estado de aviso si la capacidad es `0 W`. *(Criterios: 3.1, 3.2, 3.3)*
- [x] **T9** *(backend)* — Actualizar `controllers/resumen.py` para incluir el resumen eléctrico calculado en el contexto de `templates/resumen.html`. *(Criterios: 3.1, 3.2, 3.3)*
- [x] **T10** *(frontend)* — Agregar en `templates/resumen.html` la tarjeta de ancho completo de consumo eléctrico y fuente de poder (vatios totales, potencia recomendada `+30 %`, capacidad configurada, semáforo y aviso si falta definir la capacidad). *(Criterios: 3.1, 3.2, 3.3)*

## 4. Decisiones
1. **Guardar presupuesto y capacidad de fuente juntos en `configuracion` desde T1:** Crear ambos campos en una tabla de fila única (`id = 1`) desde la Historia 1 evita migraciones de base de datos en la Historia 3 y mantiene el formulario de componentes sin campos condicionales.
2. **Separar los controladores por página (`componentes.py` y `resumen.py`) con redirección inicial en `/`:** Permite construir y probar la Historia 1 completa por sí sola con `python app.py` y garantiza que cada controlador tenga una responsabilidad pequeña y clara.
3. **Editar componentes recargando `/componentes` sin JavaScript:** Al pulsar Editar en una pieza, el formulario superior se precarga con sus datos vía servidor (HTML + Flask), cumpliendo la regla de cero JavaScript y manteniendo una experiencia limpia en celular.
