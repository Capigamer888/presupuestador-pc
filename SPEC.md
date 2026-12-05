# Especificación Funcional: Presupuestador de Armado de PC

## 1. Problema
Una persona en Colombia que quiere armar su computador a medida hoy anota precios y piezas en notas sueltas o chats. Como resultado, suele pasarse de su presupuesto en pesos colombianos, olvidar componentes o desequilibrar la inversión entre piezas clave como la GPU y la fuente de poder.

## 2. Usuarios
- **Usuario único:** Una persona en Colombia que cotiza y planea el armado de su propio computador.
- **Dispositivo:** Navegador web en su computador local (`http://localhost:5000`), con vista adaptable para consultarlo también desde un celular.

## 3. Historias de usuario
1. Como persona que arma su PC quiero definir mi presupuesto total en COP y registrar, editar o eliminar componentes con nombre, categoría, precio y consumo en vatios para llevar toda mi cotización ordenada en un solo lugar.
2. Como persona que arma su PC quiero ver en la página de inicio el resumen del presupuesto y el balance porcentual por grupo de componentes con semáforo verde, amarillo o rojo para saber de inmediato si me paso del límite o si mi inversión está desequilibrada.
3. Como persona que arma su PC quiero ver el consumo total estimado en vatios y el margen de seguridad frente a la capacidad de mi fuente de poder para asegurarme de no elegir una fuente insuficiente.

## 4. Criterios de aceptación

### Historia 1: Presupuesto total y gestión de componentes (`/componentes`)
- **1.1.** CUANDO el usuario ingresa en la configuración general de `/componentes` un presupuesto total en COP mayor a `0` y una capacidad de fuente de poder en vatios mayor o igual a `0`, y hace clic en guardar, EL SISTEMA DEBE almacenar ambos valores, mostrar un mensaje de confirmación y presentar el presupuesto formateado con punto de miles (ej. `$ 5.500.000`) y la capacidad en `W`.
- **1.2.** CUANDO el usuario completa el formulario de piezas en `/componentes` con nombre, una de las 8 categorías válidas (`CPU`, `GPU`, `Placa madre`, `RAM`, `Almacenamiento`, `Fuente de poder`, `Gabinete`, `Refrigeración`), precio en COP mayor a `0` y consumo en vatios mayor o igual a `0`, y hace clic en guardar, EL SISTEMA DEBE agregar la pieza a la lista visible (permitiendo varias piezas de la misma categoría), guardar automáticamente `0 W` si la categoría es `Fuente de poder`, y ofrecer acciones para editarla o eliminarla.
- **1.3.** SI el usuario deja vacío el nombre o la categoría, ingresa un presupuesto o precio menor o igual a `0`, o ingresa una capacidad de fuente o un consumo en vatios negativo, ENTONCES EL SISTEMA DEBE impedir el guardado y mostrar un mensaje de error claro indicando qué dato corregir.

### Historia 2: Resumen del presupuesto y balance con semáforo (`/`)
- **2.1.** CUANDO el usuario abre `/` con un presupuesto y componentes guardados, EL SISTEMA DEBE mostrar presupuesto total, costo acumulado y saldo disponible en COP con punto de miles, el porcentaje usado del presupuesto y un semáforo general: verde si usa menos del `85 %` sin alertas de balance, amarillo entre `85 %` y `100 %`, y rojo si supera el `100 %` (saldo negativo) o si alguna categoría clave rompe su rango recomendado.
- **2.2.** CUANDO el usuario revisa las tarjetas de balance en `/`, EL SISTEMA DEBE mostrar el subtotal en COP (sumando todas las piezas de cada categoría), el porcentaje sobre el presupuesto total y el semáforo de cada grupo:
  - **GPU:** si no hay GPU registrada (`0 %`), estado neutro/verde con la etiqueta `"Sin GPU dedicada"` (sin alerta); verde hasta `40 %`, amarillo entre `40,1 %` y `45 %`, rojo sobre `45 %`.
  - **Bloque base (`CPU + Placa madre + RAM`):** verde entre `30 %` y `40 %`, amarillo entre `25 %` y `29,9 %` o entre `40,1 %` y `45 %`, rojo por fuera de ese rango (`< 25 %` o `> 45 %`).
  - **Fuente de poder:** rojo debajo de `8 %`, amarillo entre `8 %` y `9,9 %`, verde desde `10 %`.
- **2.3.** SI no se ha definido un presupuesto total o no hay componentes registrados al abrir `/`, ENTONCES EL SISTEMA DEBE mostrar `$ 0` y `0 %` sin errores en pantalla, junto con un aviso visible y un enlace a `/componentes` para comenzar la cotización.

### Historia 3: Consumo estimado y margen de seguridad de la fuente (`/`)
- **3.1.** CUANDO existen componentes registrados y una capacidad nominal de fuente de poder en vatios configurada, EL SISTEMA DEBE mostrar en `/` el consumo estimado total (suma de vatios de todas las piezas, con las piezas de categoría `Fuente de poder` en `0 W`), la potencia recomendada con `+30 %` de margen (`consumo total × 1,30`) y el margen respecto a la capacidad de la fuente.
- **3.2.** CUANDO el sistema evalúa la capacidad de la fuente frente al consumo en `/`, EL SISTEMA DEBE mostrar semáforo verde si la capacidad es mayor o igual a la potencia recomendada (`≥ consumo × 1,30`), amarillo si cubre el consumo pero sin llegar al `+30 %` de margen, y rojo si la capacidad es menor al consumo estimado total.
- **3.3.** SI la capacidad de la fuente de poder no ha sido definida (es `0 W` o está vacía) al abrir `/`, ENTONCES EL SISTEMA DEBE mostrar el consumo total estimado y la potencia recomendada (`+30 %`) junto con un aviso visible indicando que falta ingresar la capacidad de la fuente para evaluar el margen de seguridad.

## 5. Alcance

### Entra en la versión 1
- Definir y actualizar en `/componentes` (configuración general del armado) el presupuesto total en pesos colombianos (COP) y la capacidad nominal de la fuente de poder en vatios (W).
- Registrar, listar, editar y eliminar componentes dentro de las 8 categorías válidas en `/componentes`, permitiendo múltiples piezas de la misma categoría y fijando en `0 W` automático la categoría `Fuente de poder`.
- Mostrar en `/` el resumen del presupuesto (total, acumulado y disponible), el balance porcentual por grupo de componentes con semáforo verde/amarillo/rojo (incluyendo estado `"Sin GPU dedicada"` si no hay GPU) y el consumo eléctrico con margen de seguridad (`+30 %`).
- Persistencia local en SQLite (`datos.db`), en español y con diseño adaptable a celular.

### NO entra en la versión 1
- Usuarios, contraseñas ni inicio de sesión.
- Uso de inteligencia artificial o recomendaciones automáticas de piezas.
- Conexión a tiendas en línea, precios automáticos o conversión de TRM.
- Validación automática de compatibilidad técnica (sockets, RAM DDR4/DDR5, medidas físicas o conectores).
- Múltiples cotizaciones simultáneas, pagos, importación/exportación de archivos o sincronización entre varios dispositivos.

## 6. Datos
Se guardan dos entidades en SQLite (`datos.db`):

1. **Configuración del armado** (registro único editable en `/componentes`):
   - `presupuesto_cop`: entero mayor a `0`, monto total del presupuesto en pesos colombianos.
   - `capacidad_fuente_w`: entero mayor o igual a `0`, potencia nominal en vatios de la fuente elegida.
2. **Componentes** (una fila por pieza registrada; se permiten varias filas con la misma categoría):
   - `id`: identificador numérico único.
   - `nombre`: texto obligatorio con el nombre o modelo del componente.
   - `categoria`: texto obligatorio dentro de las 8 categorías (`CPU`, `GPU`, `Placa madre`, `RAM`, `Almacenamiento`, `Fuente de poder`, `Gabinete`, `Refrigeración`).
   - `precio_cop`: entero mayor a `0`, valor del componente en pesos colombianos.
   - `consumo_w`: entero mayor o igual a `0`, consumo estimado en vatios (se guarda automáticamente en `0` cuando `categoria` es `Fuente de poder`).

## 7. Definición de terminado
- Todos los criterios de aceptación (1.1 a 3.3) se cumplen comprobándolos con clics en el navegador.
- Al cerrar la app y volver a abrirla, el presupuesto, la capacidad de la fuente y los componentes guardados siguen disponibles.
- La aplicación arranca sin errores con `python app.py`, crea `datos.db` automáticamente si no existe, todos los textos están en español y se visualiza correctamente en computador y celular.

## 8. Preguntas abiertas
