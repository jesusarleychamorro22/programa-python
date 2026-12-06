# programa-python

**Fase 5 – Evaluación Final POA**
Curso: Fundamentos de Programación (213022) – UNAD
Programa: Ingeniería de Sistemas

**Estudiante:** jesus arley chamorro zambrano
**Grupo:** 213022_270
**Centro:** zona occidente dosquebradas

## Problema 2: Promoción en el menú de un restaurante

El menú de un restaurante se guarda en una matriz con el formato
`[Nombre del producto, Categoría, Precio base]`. El programa aplica un
descuento del 15 % a los productos de la categoría objetivo ("Platos fuertes")
cuyo precio base sea mayor a 20.000, y muestra el nombre, el precio base y el
precio final de cada producto.

## Contenido

- `problema2_promocion_menu.py`: solución en Python.

## Estructura del código

- `calcular_precio_final(categoria, precio_base)`: función que retorna el precio final.
- `mostrar_reporte(menu)`: recorre la matriz con un `for` y muestra el reporte.
- `main()`: define la matriz del menú y ejecuta el programa.

## Cómo ejecutarlo

1. Instala Python 3.
2. Descarga el archivo `problema2_promocion_menu.py`.
3. En la terminal ejecuta:

   python problema2_promocion_menu.py
