# Reabastecimiento de inventarios (Python)

Programa de consola en Python que calcula cuántas unidades pedir de cada artículo de un inventario ficticio y muestra un reporte con indicadores resumen.

## Qué resuelve
Cada artículo tiene su propio stock mínimo. El programa aplica la regla artículo por artículo:

- Si el stock actual es menor que el mínimo, se pide la diferencia.
- Si es mayor o igual, se pide 0.

El excedente de un artículo no compensa el faltante de otro, por eso el cálculo no se hace con totales.

## Archivos
- `inventario.py`: matriz de 6 artículos (código, nombre, stock actual, stock mínimo), la función `calcular_pedido`, la función `generar_reporte` (ciclo `for` con contadores) y el reporte en consola.
- `test_inventario.py`: 17 pruebas con `unittest`.

## Cómo ejecutarlo
Requiere Python 3 y no usa librerías externas.

```
python inventario.py
```

## Cómo interpretar el reporte
Cada fila muestra código, nombre, stock actual, stock mínimo, cantidad a pedir y estado (`Reabastecer` si se pide algo, `Suficiente` si no). Al final, el resumen indica artículos procesados, artículos por reabastecer, artículos sin necesidad de pedido y total de unidades por solicitar.

Salida esperada:

```
REPORTE DE REABASTECIMIENTO DE INVENTARIO
=======================================================================
Código  Nombre         Stock actual Stock mínimo   A pedir  Estado
-----------------------------------------------------------------------
TEC001  Teclado                   4           10         6  Reabastecer
TEC002  Monitor                  12            8         0  Suficiente
TEC003  Cable HDMI               20           20         0  Suficiente
TEC004  Audifonos                 0            7         7  Reabastecer
TEC005  Mouse                     9           10         1  Reabastecer
TEC006  Memoria USB              15           25        10  Reabastecer
=======================================================================
RESUMEN
Artículos procesados                        6
Artículos por reabastecer                   4
Artículos sin necesidad de pedido           2
Total de unidades por solicitar            24
```

## Cómo ejecutar las pruebas
```
python -m unittest -v test_inventario
```

Los datos son ficticios. Trabajo académico de Fundamentos de Programación (UNAD).
