# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación (213022)
# Estudiante: Joan Sebastián Sáenz Figueroa
# Grupo: 213022_506
# Problema 3: Reabastecimiento de inventario


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Determina la cantidad exacta a pedir para un artículo."""
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def mostrar_informe_reabastecimiento(inventario):
    """Recorre la matriz de inventario y muestra la lista de pedidos."""
    print("=" * 60)
    print("         INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 60)
    print(f"{'Artículo':<34} | {'Cantidad a pedir':>18}")
    print("-" * 60)

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<34} | {cantidad_pedir:>10} unidades")

    print("=" * 60)


def main():
    # Matriz: [Código, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["SRV-001", "Servidor Xeon E5 2697 v4", 3, 8],
        ["SRV-002", "Memoria RAM DDR4 ECC 2600MHz", 16, 12],
        ["SRV-003", "Fuente Dell PowerEdge 600W", 4, 10],
        ["SRV-004", "Radeon Pro V340", 5, 5],
        ["SRV-005", "Disco SSD NVMe 1TB", 2, 6],
    ]

    mostrar_informe_reabastecimiento(inventario)
    input("\nPresione Enter para salir...")


if __name__ == "__main__":
    main()
