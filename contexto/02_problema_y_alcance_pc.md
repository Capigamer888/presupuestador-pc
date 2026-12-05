# Contexto del Proyecto: Presupuestador de Armado de PC

## Definición del problema
**Quien:** Una persona en Colombia que quiere armar su computador a medida.
**Necesita:** Registrar y comparar los componentes (CPU, GPU, placa madre, RAM, almacenamiento, fuente de poder, gabinete y refrigeración) frente a su presupuesto total en pesos colombianos (COP).
**Porque hoy:** Lo anota en notas sueltas o chats, termina pasándose del límite de dinero o desequilibrando la inversión entre piezas (por ejemplo, comprando una GPU costosa con una fuente genérica).

## Reglas de negocio de referencia (Colombia)
- **Moneda:** Pesos colombianos (COP), formateados con punto de miles (ej. `$ 4.500.000`).
- **Categorías principales:** CPU, GPU, Placa madre, RAM, Almacenamiento, Fuente de poder, Gabinete, Refrigeración.
- **Balance orientativo de inversión (PC Gamer / Productividad):**
  - **GPU:** ideal hasta 40 % – 45 % del presupuesto total.
  - **CPU + Placa madre + RAM:** alrededor de 30 % – 40 %.
  - **Fuente de poder:** mínimo 8 % – 10 % del presupuesto (alerta si es demasiado baja para evitar fuentes genéricas sin certificación).
- **Consumo estimado (TDP/vatios):** sumar el consumo estimado en watts de las piezas y sugerir un margen de seguridad (ej. +30 % sobre el consumo total) para validar si la fuente elegida alcanza.
- **Semáforo presupuestal:**
  - Verde: dentro del presupuesto y balance recomendado.
  - Amarillo: cerca del límite (ej. entre 85 % y 100 % del presupuesto).
  - Rojo: presupuesto excedido o categoría desbalanceada.

## Propuesta de 3 historias de usuario (Versión 1)
1. **Registro de presupuesto y componentes:** Definir el presupuesto total y agregar/editar/eliminar componentes con nombre, categoría, precio (COP) y consumo estimado (W), o importar una lista desde CSV.
2. **Resumen y balance de inversión:** Ver costo acumulado, saldo disponible, porcentaje usado del presupuesto y tarjetas con semáforo verde/rojo por grupo de componentes.
3. **Cálculo de consumo y fuente recomendada:** Ver el total de vatios estimados y el margen de seguridad respecto a la capacidad de la fuente de poder seleccionada.

## Fuera de la Versión 1
- Usuarios y contraseñas (login).
- Conexión a tiendas en línea o scraping de precios en vivo.
- Verificación automática avanzada de sockets, dimensiones físicas de gabinete o compatibilidad eléctrica compleja.
- Uso de IA dentro de la aplicación.
