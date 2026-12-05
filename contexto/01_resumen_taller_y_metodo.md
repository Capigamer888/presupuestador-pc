# Resumen del Taller y Método de Ingeniería con Agentes

**Taller:** Del vibe coding a la ingeniería (Estud-IA · Nodo EAFIT)
**Herramienta:** Google Antigravity (Plan B · Modo local)
**Proyecto:** Presupuestador de armado de PC (`mi-proyecto`)

## El método en 6 pasos
1. **Especificar:** Definir el problema, reglas del negocio (`NEGOCIO.md`) y criterios de aceptación (`SPEC.md`).
2. **Planear:** Diseñar archivos, datos y tareas pequeñas por historia (`PLAN.md`).
3. **Construir:** Implementar una sola historia de usuario a la vez en orden: `datos` -> `backend` -> `frontend`.
4. **Probar:** Un agente independiente (`tester`) compara el código contra `SPEC.md` (`QA.md`) y un humano valida con clics.
5. **Corregir:** Arreglar únicamente lo marcado como `NO CUMPLE`.
6. **Repetir:** Pasar a la siguiente historia solo cuando la anterior esté aprobada.

## Organización del equipo humano
- **Dueño del producto:** Decide qué entra y qué no. Aprueba `SPEC.md`.
- **Piloto:** Maneja el teclado, pega prompts y abre los archivos.
- **Verificador:** Prueba la app en el navegador con clics y valida los reportes de `QA.md`.

## Criterios de valoración final (demo de 2 minutos)
1. ¿Resuelve el problema elegido?
2. ¿Funciona sin errores?
3. ¿La entiende otra persona sin explicación?

En la presentación se muestra: el problema en una frase, un criterio de aceptación cumpliéndose en vivo y un defecto encontrado por el tester junto con su corrección.
