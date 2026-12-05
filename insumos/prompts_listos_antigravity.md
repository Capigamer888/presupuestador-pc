# Prompts Listos para Google Antigravity · Presupuestador de Armado de PC

Copia y pega estos prompts en orden dentro de tu proyecto `mi-proyecto` en Google Antigravity.

---

## Prompt 1 · Experto (`/experto`)
```text
/experto Tu especialidad hoy: especialista en armado de PCs a medida y hardware en Colombia, enfocado en relación calidad-precio y balance de presupuesto.

Nuestro problema: una persona que quiere armar su computador necesita registrar y comparar los componentes (CPU, GPU, RAM, placa madre, almacenamiento, fuente de poder, gabinete y refrigeración) frente a su presupuesto total en pesos colombianos, porque hoy lo anota en notas sueltas y termina pasándose del límite o desequilibrando la inversión entre piezas.

Ten en cuenta estos conceptos y explícalos en el vocabulario: presupuesto total; costo acumulado; saldo disponible; categorías de componentes (CPU, GPU, placa madre, RAM, almacenamiento, fuente de poder, gabinete, refrigeración); balance de inversión (porcentaje que se lleva cada componente respecto al total); consumo estimado (TDP/vatios) y margen de seguridad en la fuente; y relación rendimiento-precio. Usa como referencia reglas prácticas de armado en Colombia (por ejemplo: que la GPU no supere el 40-45 % del presupuesto en un PC gamer o que la fuente de poder no sea menos del 8-10 % para evitar fuentes genéricas). La app es sencilla: no usa IA, no se conecta a tiendas en línea y no verifica compatibilidad eléctrica avanzada automáticamente.

Escribe NEGOCIO.md. Al terminar, muéstrame el resumen y espera.
```

---

## Prompt 2 · Analista (`/analista`)
```text
/analista Nuestra idea: una app web sencilla para presupuestar el armado de un PC en pesos colombianos. La usa una sola persona desde su computador. Debe hacer tres cosas: 1) definir un presupuesto total y registrar componentes con nombre, categoría (CPU, GPU, placa madre, RAM, almacenamiento, fuente de poder, gabinete, refrigeración), precio en COP y consumo estimado en vatios (W), permitiendo editar o eliminar piezas; 2) mostrar en la página de inicio el resumen del presupuesto (total, acumulado y disponible) y el balance porcentual por grupo de componentes con semáforo verde, amarillo o rojo según las reglas de NEGOCIO.md; 3) calcular el consumo total en vatios y el margen de seguridad frente a la capacidad de la fuente de poder. No lleva usuarios ni contraseñas y no usa IA.

Escribe SPEC.md a partir de esta idea y de NEGOCIO.md. Al terminar, muéstrame el resumen y las preguntas abiertas, y espera.
```

---

## Prompt 3 · Responder preguntas del Analista (`/analista`)
```text
/analista Respuestas a las preguntas abiertas:
1. [ESCRIBE TU RESPUESTA 1]
2. [ESCRIBE TU RESPUESTA 2]
3. [ESCRIBE TU RESPUESTA 3]

Actualiza SPEC.md con estas respuestas y deja vacía la sección de preguntas abiertas.
```

---

## Prompt 4 · Arquitecto (`/arquitecto`)
```text
/arquitecto SPEC.md está aprobado. Escribe PLAN.md. Al terminar, muéstrame la lista de tareas y espera.
```

---

## Prompt 5 · Construir Historia 1 (`/plan`)
```text
/plan Construye solo la historia 1 de PLAN.md, cumpliendo AGENTS.md. Trabaja en este orden y un rol a la vez: skill datos, luego skill backend y por último skill frontend.
```

---

## Prompt 6 · Tester Historia 1 (`/tester`)
```text
/tester Revisa la historia 1 contra SPEC.md, guarda el reporte en QA.md y muéstrame el resumen.
```

---

## Prompt 7 · Corregir defectos de Historia 1
```text
Corrige únicamente lo que QA.md marca como NO CUMPLE en la historia 1. Usa la skill que corresponda según el archivo del defecto: datos, backend o frontend. No toques nada más.
```

---

## Prompt 8 · Construir Historia 2 (`/plan`)
```text
/plan Construye solo la historia 2 de PLAN.md, cumpliendo AGENTS.md. Trabaja en este orden y un rol a la vez: skill datos, luego skill backend y por último skill frontend.
```

---

## Prompt 9 · Pulir diseño (`/frontend`)
```text
/frontend Rediseña toda la app sin cambiar rutas, controladores ni modelos. Quiero un panel limpio de presupuesto de armado de PC: barra superior fija con el nombre de la app y el menú (Resumen y Componentes); página de inicio con tarjetas de cifras (presupuesto total, acumulado y disponible), tarjetas de indicador por categoría con porcentaje en grande, barra de progreso con marca de meta y etiqueta verde/roja, y tarjeta de consumo eléctrico; formulario de nuevo componente en una sola tarjeta con campos bien alineados; y lista de componentes en tabla limpia con botón de eliminar. Solo CSS propio en static/estilos.css y adaptable a celular. Al terminar dime qué archivos cambiaste y cómo verlo.
```
