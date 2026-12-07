# Estudiante: Juan Camilo Mejia Rodriguez
# Fundamentos de Programacion (213022), grupo 213022_639 - Fase 5, Problema 3
# Problema 3: reabastecimiento de inventarios (datos ficticios)
# Cada fila: [codigo, nombre, stock_actual, stock_minimo]
inventario = [
    ["TEC001", "Teclado", 4, 10],
    ["TEC002", "Monitor", 12, 8],
    ["TEC003", "Cable HDMI", 20, 20],
    ["TEC004", "Audifonos", 0, 7],
    ["TEC005", "Mouse", 9, 10],
    ["TEC006", "Memoria USB", 15, 25],
]


def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Formato de columnas del reporte (texto alineado)
FORMATO = "{:<8}{:<14}{:>13}{:>13}{:>10}  {}"
ENCABEZADO = FORMATO.format("Código", "Nombre", "Stock actual", "Stock mínimo", "A pedir", "Estado")
ANCHO = 71


def generar_reporte(datos):
    # Recorre la matriz, arma una linea por articulo y calcula los indicadores
    lineas = []
    procesados = 0
    por_reabastecer = 0
    sin_pedido = 0
    unidades = 0
    for fila in datos:
        pedido = calcular_pedido(fila[2], fila[3])
        if pedido > 0:
            estado = "Reabastecer"
            por_reabastecer = por_reabastecer + 1
        else:
            estado = "Suficiente"
            sin_pedido = sin_pedido + 1
        procesados = procesados + 1
        unidades = unidades + pedido
        lineas.append(FORMATO.format(fila[0], fila[1], fila[2], fila[3], pedido, estado))
    resumen = {
        "procesados": procesados,
        "por_reabastecer": por_reabastecer,
        "sin_pedido": sin_pedido,
        "unidades": unidades,
    }
    return lineas, resumen


if __name__ == "__main__":
    lineas, resumen = generar_reporte(inventario)
    print("REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * ANCHO)
    print(ENCABEZADO)
    print("-" * ANCHO)
    for linea in lineas:
        print(linea)
    print("=" * ANCHO)
    print("RESUMEN")
    print(f"{'Artículos procesados':<40}{resumen['procesados']:>5}")
    print(f"{'Artículos por reabastecer':<40}{resumen['por_reabastecer']:>5}")
    print(f"{'Artículos sin necesidad de pedido':<40}{resumen['sin_pedido']:>5}")
    print(f"{'Total de unidades por solicitar':<40}{resumen['unidades']:>5}")
