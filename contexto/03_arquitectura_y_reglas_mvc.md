# Arquitectura Obligatoria (Python + Flask + SQLite · MVC)

## Stack tecnológico permitido
- **Lenguaje y servidor:** Python 3.10+ con Flask.
- **Base de datos:** SQLite usando únicamente el módulo nativo `sqlite3` (archivo local `datos.db`, creado automáticamente al arrancar).
- **Vistas:** HTML con plantillas Jinja2.
- **Estilos:** CSS propio en `static/estilos.css` (basado en `Kit_de_diseno`).
- **Prohibido:** Otros frameworks, ORM, npm, CDN, librerías externas de JavaScript, APIs externas e IA dentro de la app.

## Estructura de archivos y separación de capas
- `app.py`: Crea la instancia de Flask (`app`) y registra los controladores.
- `models/datos.py`: **Único archivo que usa `sqlite3`.** Crea tablas y expone funciones CRUD en español.
- `models/reglas.py`: **Toda la lógica de negocio:** validaciones, porcentajes de presupuesto, semáforos y cálculo de margen de vatios. Sin SQL.
- `controllers/`: Rutas de Flask que reciben peticiones, llaman al modelo y renderizan plantillas o redirigen. Sin SQL ni cálculos de negocio.
- `templates/`: Plantillas Jinja2 que extienden `base.html`. Solo muestran datos; no calculan.
- `static/estilos.css`: Hoja de estilos.
- `requirements.txt`: Solo `flask`.

## Rutas definidas para este proyecto
- `/` -> Resumen del presupuesto, cifras principales, tarjetas de balance y cálculo de fuente.
- `/componentes` -> Formulario de registro, importador CSV (si aplica) y tabla/lista de componentes.

## Ejecución local
```bash
python -m pip install -r requirements.txt
python app.py
```
Abrir en el navegador: `http://localhost:5000`
