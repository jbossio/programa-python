# -*- coding: utf-8 -*-
"""
===============================================================================
 UNAD - Fundamentos de Programación (213022)
 Fase 5 - Evaluación Final POA
 Problema 2: Promoción sobre el menú de un restaurante

 Autor   : Jorge Luis Bossio Retamozo
 Contexto: Restaurante "Sabor & Arte"

 Descripción:
   El menú se guarda en una matriz donde cada fila tiene el formato
       [Nombre del producto, Categoría, Precio base]
   Se aplica un 15 % de descuento a los productos que:
       1) pertenezcan a la categoría objetivo, Y
       2) tengan un precio base MAYOR al umbral establecido.
   Si no se cumplen ambas condiciones, se mantiene el precio base.

 Paradigma: programación estructurada (constantes, matriz, funciones,
            estructuras condicionales y repetitivas).
===============================================================================
"""

# -----------------------------------------------------------------------------
# 1. CONSTANTES DE LA PROMOCIÓN (reglas de negocio)
# -----------------------------------------------------------------------------
CATEGORIA_OBJETIVO = "Plato fuerte"   # categoría que recibe la promoción
UMBRAL_PRECIO = 25000                 # el precio base debe ser MAYOR a este valor
PORCENTAJE_DESCUENTO = 15             # descuento en porcentaje

# Índices de las columnas de la matriz (evita "números mágicos")
COL_NOMBRE = 0
COL_CATEGORIA = 1
COL_PRECIO = 2

# -----------------------------------------------------------------------------
# 2. DATOS INICIALES: matriz del menú (9 productos, 4 categorías)
# -----------------------------------------------------------------------------
menu = [
    # [Nombre del producto,      Categoría,      Precio base (COP)]
    ["Bandeja paisa",            "Plato fuerte", 32000],
    ["Mojarra frita",            "Plato fuerte", 38000],
    ["Sancocho de gallina",      "Plato fuerte", 25000],
    ["Arroz con pollo",          "Plato fuerte", 24000],
    ["Patacón con hogao",        "Entrada",      12000],
    ["Arepa de huevo",           "Entrada",       5000],
    ["Limonada de coco",         "Bebida",        9000],
    ["Jugo de corozo",           "Bebida",        6000],
    ["Postre de natas",          "Postre",        8000],
]


# -----------------------------------------------------------------------------
# 3. MÓDULOS (funciones)
# -----------------------------------------------------------------------------
def aplica_promocion(categoria, precio_base):
    """Devuelve True si el producto cumple LAS DOS condiciones de la promoción."""
    return categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO


def calcular_precio_final(categoria, precio_base):
    """
    Calcula el precio final de un producto.
    - Si cumple la promoción: precio_base menos el 15 %.
    - Si no la cumple: se mantiene el precio base.
    """
    if aplica_promocion(categoria, precio_base):
        descuento = precio_base * PORCENTAJE_DESCUENTO / 100
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    return round(precio_final)


def formato_pesos(valor):
    """Convierte un número en texto con formato de pesos colombianos: $ 32.000"""
    return "$ " + format(valor, ",").replace(",", ".")


def mostrar_encabezado():
    """Imprime el título del informe y las reglas de la promoción."""
    print("=" * 75)
    print("SABOR & ARTE  ·  INFORME DE PROMOCIÓN DEL MENÚ".center(75).rstrip())
    print("=" * 75)
    print(f"  Categoría objetivo : {CATEGORIA_OBJETIVO}")
    print(f"  Umbral de precio   : mayor a {formato_pesos(UMBRAL_PRECIO)}")
    print(f"  Descuento          : {PORCENTAJE_DESCUENTO} %")
    print("-" * 75)
    print(f"  {'PRODUCTO':<22}{'CATEGORÍA':<15}{'PRECIO BASE':>13}"
          f"{'PRECIO FINAL':>15}{'PROMO':>8}")
    print("-" * 75)


def mostrar_informe(matriz):
    """
    Recorre la matriz fila por fila, calcula el precio final de cada producto
    y muestra el informe con un resumen al final.
    """
    mostrar_encabezado()

    total_promocion = 0      # contador de productos con descuento
    ahorro_total = 0         # acumulador del ahorro para el cliente

    for fila in matriz:
        nombre = fila[COL_NOMBRE]
        categoria = fila[COL_CATEGORIA]
        precio_base = fila[COL_PRECIO]

        precio_final = calcular_precio_final(categoria, precio_base)

        if precio_final < precio_base:
            marca = "SÍ"
            total_promocion = total_promocion + 1
            ahorro_total = ahorro_total + (precio_base - precio_final)
        else:
            marca = "NO"

        print(f"  {nombre:<22}{categoria:<15}{formato_pesos(precio_base):>13}"
              f"{formato_pesos(precio_final):>15}{marca:>8}")

    print("-" * 75)
    print(f"  Productos evaluados       : {len(matriz)}")
    print(f"  Productos con promoción   : {total_promocion}")
    print(f"  Ahorro total del cliente  : {formato_pesos(ahorro_total)}"
          "  (si pide uno de cada producto)")
    print("=" * 75)


# -----------------------------------------------------------------------------
# 4. PROGRAMA PRINCIPAL
# -----------------------------------------------------------------------------
def main():
    mostrar_informe(menu)


if __name__ == "__main__":
    main()
