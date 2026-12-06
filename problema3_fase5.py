# ==============================================================================
# Nombre del estudiante: Diego Edison Rojas Silva
# Código: 1024575258
# Grupo: 213022_866
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 3
# ==============================================================================

# Matriz de inventario: [Código, Nombre del artículo, Stock actual, Stock mínimo requerido]
inventario = [
    ["ART-01", "Teclado Mecánico", 6, 15],
    ["ART-02", "Mouse Inalámbrico", 20, 12],
    ["ART-03", "Monitor 24 Pulgadas", 4, 10],
    ["ART-04", "Cable HDMI 2m", 15, 15],
    ["ART-05", "Audífonos USB", 3, 8]
]


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Determina la cantidad exacta a pedir según el stock actual y el mínimo."""
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def mostrar_reporte_reabastecimiento(matriz_inventario):
    """Recorre la matriz y muestra el nombre del artículo y unidades a solicitar."""
    print("==========================================================")
    print("        REPORTE DE REABASTECIMIENTO DE INVENTARIO         ")
    print("==========================================================")

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_a_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"Artículo: {nombre} ({codigo}) | Cantidad a pedir: {cantidad_a_pedir} unidades")

    print("==========================================================")


# Ejecución principal del programa
mostrar_reporte_reabastecimiento(inventario)