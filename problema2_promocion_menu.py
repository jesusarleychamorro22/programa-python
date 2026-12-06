"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 2: Promoción en el menú de un restaurante

Estudiante: jesus arley chamorro zambrano
Grupo: 213022_270
Programa: Ingeniería de Sistemas
Centro: Escuela de Ciencias Básicas, Tecnología e Ingeniería ECBTI zona occidente dosquebradas
"""

# ---------------------------------------------------------------
# Constantes de la promoción
# ---------------------------------------------------------------
CATEGORIA_OBJETIVO = "Platos fuertes"   # categoría que recibe la promoción
UMBRAL_PRECIO = 20000                   # el precio base debe ser MAYOR a este valor
DESCUENTO = 0.15                        # 15 %


# ---------------------------------------------------------------
# Módulo (función): calcula el precio final de UN producto
# ---------------------------------------------------------------
def calcular_precio_final(categoria, precio_base):
    """Recibe la categoría y el precio base de un producto.
    Si la categoría es la objetivo y el precio base supera el umbral,
    aplica el 15 % de descuento; de lo contrario retorna el precio base."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return precio_base - (precio_base * DESCUENTO)
    else:
        return precio_base


# ---------------------------------------------------------------
# Módulo (procedimiento): muestra el reporte del menú
# ---------------------------------------------------------------
def mostrar_reporte(menu):
    """Recorre la matriz y muestra nombre, precio base y precio final."""
    print("=" * 60)
    print("            MENÚ CON PROMOCIÓN APLICADA")
    print(f"  Promoción: {int(DESCUENTO * 100)}% en '{CATEGORIA_OBJETIVO}' "
          f"con precio base > ${UMBRAL_PRECIO:,}")
    print("=" * 60)
    print(f"{'Producto':<25}{'Precio base':>15}{'Precio final':>18}")
    print("-" * 60)

    for fila in menu:
        nombre = fila[0]
        categoria = fila[1]
        precio_base = fila[2]
        precio_final = calcular_precio_final(categoria, precio_base)
        print(f"{nombre:<25}{'$' + format(precio_base, ',.0f'):>15}"
              f"{'$' + format(precio_final, ',.0f'):>18}")

    print("=" * 60)


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
def main():
    # Matriz: [Nombre del producto, Categoría, Precio base]
    menu = [
        ["Bandeja paisa",       "Platos fuertes", 32000],  # con descuento
        ["Sobrebarriga",        "Platos fuertes", 28000],  # con descuento
        ["Arroz con pollo",     "Platos fuertes", 18000],  # no supera el umbral
        ["Ensalada de la casa", "Entradas",       12000],  # otra categoría
        ["Limonada de coco",    "Bebidas",         8000],  # otra categoría
        ["Tres leches",         "Postres",        15000],  # otra categoría
        ["Filete de res",       "Platos fuertes", 20000],  # igual al umbral: sin descuento
    ]

    mostrar_reporte(menu)


main()
