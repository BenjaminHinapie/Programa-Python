"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 3: Determinación de artículos a reabastecer en inventario
Autor: Benjamin Hincapie Sanchez
"""


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad exacta a pedir para un artículo.
    - Si stock_actual < stock_minimo: retorna stock_minimo - stock_actual
    - Si stock_actual >= stock_minimo: retorna 0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def evaluar_inventario(inventario: list) -> list:
    """
    Recorre la matriz de inventario y genera una lista con el nombre
    de cada artículo y la cantidad exacta que debe solicitarse.
    """
    lista_pedidos = []

    for articulo in inventario:
        # Estructura de cada fila: [Código, Nombre, Stock actual, Stock mínimo]
        nombre_articulo = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        lista_pedidos.append([nombre_articulo, cantidad_pedir])

    return lista_pedidos


def mostrar_resultados(lista_pedidos: list) -> None:
    """Imprime en consola el nombre de cada artículo y su cantidad a pedir."""
    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    for item in lista_pedidos:
        nombre = item[0]
        cantidad = item[1]
        print(f"- {nombre}: pedir {cantidad} unidad(es)")


def main() -> None:
    # Matriz de inventario con al menos 5 artículos:
    # [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-001", "Teclado mecánico", 4, 10],
        ["ART-002", "Mouse inalámbrico", 15, 12],
        ["ART-003", "Cable HDMI 2.0", 8, 8],
        ["ART-004", "Memoria USB 64GB", 3, 15],
        ["ART-005", "Monitor 24 pulgadas", 2, 6],
        ["ART-006", "Base refrigerante", 9, 7],
    ]

    resultados = evaluar_inventario(inventario)
    mostrar_resultados(resultados)


if __name__ == "__main__":
    main()
