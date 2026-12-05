# Bitácora

- Rol experto: redactado el conocimiento del negocio (vocabulario, reglas en COP, cálculos y alcance) en `NEGOCIO.md`.
- Rol analista: redactada la especificación funcional con 3 historias de usuario, 9 criterios de aceptación, datos y preguntas abiertas en `SPEC.md`.
- Rol analista: incorporadas las 5 respuestas del equipo en `SPEC.md` y cerrada la sección de preguntas abiertas.
- Rol arquitecto: definido el plan técnico MVC (archivos, tablas SQLite, 10 tareas por historia y decisiones) en `PLAN.md`.
- Historia 1 en paralelo (T1 datos, T2-T3 backend, T4 frontend): creados `models/datos.py`, `models/reglas.py`, `controllers/componentes.py`, `app.py`, `requirements.txt`, `templates/base.html`, `templates/componentes.html` y `static/estilos.css`; verificados contratos MVC, criterios 1.1–1.3 con pruebas de integración y marcados T1–T4 en `PLAN.md`.
- Rol tester: auditada la Historia 1 contra `SPEC.md` y `AGENTS.md` (3/3 criterios cumplen, 0 defectos) y guardado el reporte en `QA.md`.
- Historia 2 en paralelo (T5-T6 backend, T7 frontend): agregada la lógica de resumen/balance en `models/reglas.py`, creada la ruta `/` en `controllers/resumen.py`, actualizada `app.py`, creada `templates/resumen.html` y añadidos estilos en `static/estilos.css`; verificados contratos, umbrales y criterios 2.1–2.3 y marcados T5–T7 en `PLAN.md`.
- Rol tester: auditada la Historia 2 contra `SPEC.md` y `AGENTS.md` (3/3 criterios cumplen, 0 defectos) y actualizado el reporte en `QA.md`.
- Historia 3 en paralelo (T8-T9 backend, T10 frontend): agregado cálculo eléctrico `+30 %` en `models/reglas.py`, actualizado `controllers/resumen.py`, añadida tarjeta de consumo en `templates/resumen.html` y estilo `.aviso-fuente` en `static/estilos.css`; verificados contratos, criterios 3.1–3.3 y regresión H1–H2, y marcados T8–T10 en `PLAN.md`.
- Rol tester: auditada la Historia 3 contra `SPEC.md` y `AGENTS.md` (3/3 criterios cumplen, 0 defectos; 9/9 acumulado V1) y actualizado el reporte en `QA.md`.
- Despliegue: agregado `.gitignore`, soporte de `/tmp/datos.db` en `models/datos.py` para Vercel y copia `public/static/estilos.css` para CDN; preparado repositorio Git para GitHub y Vercel.
