# DISEÑO.md · Referencia adaptada al Presupuestador de PC

> Nota: Copia `static/estilos.css` y `templates/base.html` desde la carpeta `Kit_de_diseno` del material del taller a tu carpeta `mi-proyecto`. Esta guía muestra cómo reutilizar exactamente las mismas clases CSS del kit para la app de armado de PC.

## Reglas
- `static/estilos.css` y `templates/base.html` no se reescriben ni se cambian sus colores.
- Todas las páginas empiezan con `{% extends "base.html" %}` y ponen su contenido en `{% block contenido %}`.
- Páginas: `/` es el resumen del presupuesto y balance; `/componentes` tiene el formulario y la lista de piezas.
- Mensajes de estado: `flash("texto", "ok")` o `flash("texto", "error")`.
- Valores en pesos colombianos con punto de miles: `$ 4.500.000`.

## 1. Encabezado de página
```html
<div class="encabezado">
  <div>
    <p class="sobre">Resumen del armado</p>
    <h1>¿Cómo va tu presupuesto de PC?</h1>
  </div>
</div>
```

## 2. Cifras de resumen (tres tarjetas)
```html
<section class="cifras">
  <div class="cifra"><span>Presupuesto total</span><strong>$ 5.000.000</strong></div>
  <div class="cifra"><span>Costo acumulado</span><strong>$ 4.350.000</strong></div>
  <div class="cifra"><span>Saldo disponible</span><strong>$ 650.000</strong></div>
</section>
```

## 3. Tarjetas de indicador (balance por grupo de componentes)
Clases de estado en la tarjeta: `verde`, `amarillo` o `rojo`.
```html
<h2 class="seccion">Balance del presupuesto</h2>
<div class="rejilla">
  <article class="tarjeta indicador verde">
    <div class="fila">
      <h3>Tarjeta gráfica (GPU)</h3>
      <span class="pastilla">Balanceada</span>
    </div>
    <p class="numero">38<small> %</small></p>
    <div class="barra-progreso"><i style="width: 38%"></i><b style="left: 45%"></b></div>
    <p class="detalle"><span>$ 1.900.000</span><span>Referencia: hasta 45 %</span></p>
  </article>
</div>
```

## 4. Tarjeta de consumo eléctrico (ancho completo)
```html
<h2 class="seccion">Consumo y fuente de poder</h2>
<article class="tarjeta indicador ancho-total verde">
  <div class="fila">
    <h3>Carga estimada sobre tu fuente de poder</h3>
    <span class="pastilla">Margen seguro</span>
  </div>
  <p class="numero">430<small> W / 750 W</small></p>
  <div class="barra-progreso"><i style="width: 57%"></i><b style="left: 75%"></b></div>
  <p class="detalle"><span>Consumo estimado: 430 W</span><span>Recomendado con margen (+30 %): 559 W</span></p>
</article>
```

## 5. Formulario de componente
```html
<section class="tarjeta">
  <h2>Agregar componente</h2>
  <form method="post" class="formulario">
    <label class="crece">Nombre <input type="text" name="nombre" placeholder="Ryzen 5 7600X" required></label>
    <label>Categoría
      <select name="categoria" required>
        <option value="">Elegir</option>
        <option value="CPU">CPU</option>
        <option value="GPU">GPU</option>
        <option value="Placa madre">Placa madre</option>
        <option value="RAM">RAM</option>
        <option value="Almacenamiento">Almacenamiento</option>
        <option value="Fuente de poder">Fuente de poder</option>
        <option value="Gabinete">Gabinete</option>
        <option value="Refrigeración">Refrigeración</option>
      </select>
    </label>
    <label>Precio (COP) <input type="number" name="precio" min="1" step="1" placeholder="950000" required></label>
    <label>Consumo (W) <input type="number" name="consumo_w" min="0" step="1" placeholder="105" required></label>
    <button type="submit" class="boton">Guardar</button>
  </form>
</section>
```
