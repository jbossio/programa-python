# Promoción del menú · Sabor & Arte

**UNAD · Fundamentos de Programación (213022) · Fase 5: Evaluación Final POA**
Autor: Jorge Luis Bossio Retamozo

Solución al **Problema 2** del banco de problemas: un restaurante guarda su menú en una matriz
`[Nombre del producto, Categoría, Precio base]` y aplica un **15 % de descuento** a los productos que
pertenecen a la categoría objetivo **y** cuyo precio base supera un umbral.

## Reglas de la promoción

| Parámetro | Valor |
|---|---|
| Categoría objetivo | `Plato fuerte` |
| Umbral de precio | mayor a $ 25.000 |
| Descuento | 15 % |

Si no se cumplen **las dos** condiciones, el precio final es igual al precio base.

## Cómo ejecutarlo

Requiere Python 3.8 o superior, sin librerías externas.

```bash
python menu_promocion.py
```

## Estructura del código

| Elemento | Propósito |
|---|---|
| Constantes | `CATEGORIA_OBJETIVO`, `UMBRAL_PRECIO`, `PORCENTAJE_DESCUENTO` |
| Matriz `menu` | 9 productos en 4 categorías (Plato fuerte, Entrada, Bebida, Postre) |
| `aplica_promocion()` | Evalúa las dos condiciones con `and` |
| `calcular_precio_final()` | Módulo principal: devuelve el precio con o sin descuento |
| `formato_pesos()` | Muestra los valores como `$ 32.000` |
| `mostrar_informe()` | Recorre la matriz con `for`, imprime la tabla y el resumen |

## Salida

```
  PRODUCTO              CATEGORÍA        PRECIO BASE   PRECIO FINAL   PROMO
  Bandeja paisa         Plato fuerte        $ 32.000       $ 27.200      SÍ
  Mojarra frita         Plato fuerte        $ 38.000       $ 32.300      SÍ
  Sancocho de gallina   Plato fuerte        $ 25.000       $ 25.000      NO
  Arroz con pollo       Plato fuerte        $ 24.000       $ 24.000      NO
  ...
  Productos con promoción   : 2
  Ahorro total del cliente  : $ 10.500  (si pide uno de cada producto)
```
