# Conocimiento del Negocio: Presupuestador de Armado de PC

## 1. Especialidad y problema
Soy especialista en armado de computadores a medida y hardware en Colombia, enfocado en lograr la mejor relación calidad-precio y un presupuesto equilibrado. Una persona que quiere armar su PC necesita registrar y comparar sus 8 categorías de componentes frente a un presupuesto total en pesos colombianos, porque anotar cotizaciones en notas sueltas la lleva a pasarse del límite o a desequilibrar la inversión entre piezas.

## 2. Vocabulario
- **Presupuesto total:** Monto máximo en pesos colombianos (COP) que la persona destina al armado completo del computador.
- **Costo acumulado:** Suma de los precios en COP de todos los componentes registrados hasta el momento en la cotización.
- **Saldo disponible:** Dinero que queda libre (o faltante, si es negativo) al restar el costo acumulado del presupuesto total.
- **Categorías de componentes:** Los 8 grupos de piezas de un PC estándar: CPU, GPU, placa madre, RAM, almacenamiento, fuente de poder, gabinete y refrigeración.
- **Balance de inversión:** Porcentaje del presupuesto total que representa cada componente o bloque para detectar gastos desproporcionados.
- **Consumo estimado (TDP/vatios):** Referencia en vatios (W) de la energía que demanda cada pieza, usada como base práctica para dimensionar la fuente.
- **Margen de seguridad en la fuente:** Colchón adicional de potencia (al menos +30 % sobre el consumo estimado) que evita forzar la fuente ante picos de carga.
- **Relación rendimiento-precio:** Equilibrio entre el desempeño real que aporta cada componente para el uso previsto y su costo en el mercado colombiano.

## 3. Reglas del negocio
1. **Moneda y montos válidos:** Todo dinero se registra en pesos colombianos (COP) enteros, sin centavos y con punto de miles (ej. `$ 5.500.000`). El presupuesto total y el precio de cada pieza deben ser mayores a `$ 0`; el consumo estimado debe ser mayor o igual a `0 W`.
2. **Categorías cerradas:** Cada pieza debe asignarse a una de las 8 categorías válidas: `CPU`, `GPU`, `Placa madre`, `RAM`, `Almacenamiento`, `Fuente de poder`, `Gabinete` o `Refrigeración`.
3. **Tope de inversión en GPU (PC gamer):** La tarjeta gráfica no debería superar el `40 % – 45 %` del presupuesto total; si excede el `45 %`, la app debe mostrar una alerta de desbalance.
4. **Inversión mínima en fuente de poder:** La fuente debe representar al menos el `8 % – 10 %` del presupuesto total; si queda por debajo del `8 %`, la app alerta para evitar fuentes genéricas sin certificación (80 Plus) que ponen en riesgo el hardware.
5. **Rango del bloque base (CPU + Placa madre + RAM):** La suma de estos tres componentes debe ubicarse cerca del `30 % – 40 %` del presupuesto total para evitar cuellos de botella o gastos excesivos en la placa madre.
6. **Semáforo presupuestal:** Verde cuando el costo acumulado es menor al `85 %` del presupuesto y las categorías están balanceadas; Amarillo cuando está entre `85 %` y `100 %`; Rojo cuando supera el `100 %` (saldo negativo) o alguna categoría clave rompe su rango recomendado.
7. **Margen eléctrico de la fuente (+30 %):** La potencia sugerida de la fuente debe ser al menos `1,30` veces el consumo estimado total de las piezas (la fuente se registra con `0 W` de consumo propio).

> **Nota sobre límites de precisión:** El TDP publicado por los fabricantes es una medida térmica orientativa y no siempre coincide con los picos reales de consumo eléctrico en GPU modernas, por eso el margen del `+30 %` es aproximado y conviene elegir siempre el siguiente escalón comercial de fuente (ej. 650 W, 750 W u 850 W). Además, los porcentajes de balance aplican sobre todo a PC gamer o de creación con GPU dedicada (un PC de oficina sin GPU dedicada tendrá otra distribución) y los precios locales en Colombia varían según la TRM del dólar y el distribuidor.

## 4. Cálculos
Ejemplos basados en un armado de referencia en Colombia con un presupuesto total de **`$ 5.500.000`**:
- CPU (`$ 980.000`, `105 W`), Placa madre (`$ 590.000`, `35 W`), RAM (`$ 480.000`, `10 W`), GPU (`$ 1.950.000`, `245 W`), Almacenamiento (`$ 310.000`, `8 W`), Fuente de poder 850 W (`$ 520.000`, `0 W`), Gabinete (`$ 290.000`, `15 W`) y Refrigeración (`$ 180.000`, `10 W`).

1. **Costo acumulado**
   - Fórmula: `Costo acumulado = Σ precio_cop de todos los componentes`
   - Ejemplo: `$ 980.000 + $ 590.000 + $ 480.000 + $ 1.950.000 + $ 310.000 + $ 520.000 + $ 290.000 + $ 180.000 = $ 5.300.000`

2. **Saldo disponible**
   - Fórmula: `Saldo disponible = Presupuesto total - Costo acumulado`
   - Ejemplo: `$ 5.500.000 - $ 5.300.000 = $ 200.000` (si el costo fuera `$ 5.700.000`, el saldo sería `- $ 200.000` y pasaría a rojo).

3. **Porcentaje usado del presupuesto**
   - Fórmula: `% usado = (Costo acumulado / Presupuesto total) × 100`
   - Ejemplo: `($ 5.300.000 / $ 5.500.000) × 100 = 96,4 %` (estado Amarillo, entre `85 %` y `100 %`).

4. **Balance de inversión por componente o bloque**
   - Fórmula: `% del presupuesto = (Suma precio_cop del componente o bloque / Presupuesto total) × 100`
   - Ejemplo:
     - GPU: `($ 1.950.000 / $ 5.500.000) × 100 = 35,5 %` (correcto, debajo del tope de `45 %`).
     - Bloque base (CPU + Placa madre + RAM): `($ 2.050.000 / $ 5.500.000) × 100 = 37,3 %` (correcto, dentro de `30 % – 40 %`).
     - Fuente de poder: `($ 520.000 / $ 5.500.000) × 100 = 9,5 %` (correcto, por encima del piso de `8 %`).

5. **Consumo estimado total (W)**
   - Fórmula: `Consumo total (W) = Σ consumo_w de todos los componentes`
   - Ejemplo: `105 + 35 + 10 + 245 + 8 + 0 + 15 + 10 = 428 W`

6. **Potencia recomendada de la fuente (+30 % de margen)**
   - Fórmula: `Potencia recomendada (W) = Consumo total (W) × 1,30`
   - Ejemplo: `428 W × 1,30 = 556,4 W` → se recomienda al menos una fuente certificada de **`650 W`**. Si se registra una de `850 W`, el margen real frente al consumo estimado es `((850 - 428) / 428) × 100 = 98,6 %`.

## 5. Errores típicos
- **Ahorrar en la fuente de poder:** Comprar una GPU de `$ 2.000.000` y conectarla a una fuente genérica de `$ 120.000` sin certificación, arriesgando fallas o daños en todo el PC.
- **Sobregastar en GPU y descuidar la base:** Destinar más del `50 %` del presupuesto a la tarjeta gráfica y terminar con un procesador limitado, poca RAM o un disco pequeño.
- **Pagar de más por estética o placa madre:** Gastar una parte alta del dinero en luces RGB, gabinete costoso o placa tope de gama en lugar de mejorar CPU o GPU.
- **Cotizar en notas sueltas o chats:** Olvidar sumar el gabinete, la refrigeración o el SSD y terminar excediendo el presupuesto en `$ 400.000` o más.
- **Elegir una fuente al límite de vatios:** Comprar una fuente casi igual al TDP sumado sin dejar el `+30 %` de margen para picos de energía ni futuras actualizaciones.

## 6. Lo mínimo útil
1. **Gestión del presupuesto y las piezas:** Definir el presupuesto total en COP y agregar, editar o eliminar componentes con categoría, nombre, precio en COP y consumo estimado en vatios.
2. **Resumen de presupuesto y balance:** Ver en una sola pantalla el costo acumulado, el saldo disponible, el porcentaje usado y las alertas visuales (semáforo) para GPU, bloque base y fuente de poder.
3. **Estimación de consumo y fuente sugerida:** Sumar automáticamente los vatios de las piezas y mostrar la potencia mínima recomendada con el margen de seguridad del `+30 %`.

## 7. Fuera de la versión 1
- **Conexión a tiendas en línea o precios automáticos:** Consulta en vivo a tiendas colombianas o internacionales, scraping de precios y cálculo de TRM o envíos.
- **Verificación automática de compatibilidad técnica:** Validación de sockets entre CPU y placa madre, tipo de RAM (DDR4/DDR5), dimensiones físicas del gabinete o conectores eléctricos avanzados.
- **Inteligencia artificial o benchmarks integrados:** Recomendaciones automáticas de piezas o cálculo estimado de FPS por videojuego.
- **Usuarios, cuentas y nube:** Inicio de sesión, contraseñas o guardado de múltiples cotizaciones compartibles entre varios usuarios.
