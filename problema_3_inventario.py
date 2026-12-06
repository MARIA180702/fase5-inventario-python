"""Fase 5 - Problema 3: cantidad exacta de reabastecimiento.

Curso: Fundamentos de Programación, código 213022 - UNAD.
Cada fila contiene: [código, nombre, stock actual, stock mínimo].
Se usan cantidades enteras no negativas y la misma unidad por artículo.
"""


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Devuelve el faltante para alcanzar el mínimo, o cero."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def main():
    """Crea la matriz y muestra el pedido de cada artículo."""
    inventario = [
        ["A001", "Arroz", 3, 10],
        ["A002", "Café", 12, 10],
        ["A003", "Azúcar", 5, 5],
        ["A004", "Leche", 0, 8],
        ["A005", "Vasos", 19, 20],
    ]

    print("INFORME DE REABASTECIMIENTO")
    print(f"{'Artículo':<20}{'Cantidad a pedir':>18}")
    print("-" * 38)

    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<20}{cantidad:>18}")


if __name__ == "__main__":
    main()
