# ====================================================================
# Nombre: Yon Fredi Mulcué Oteca
# Grupo: 628
# Programa: Ingeniería de Sistemas
# Código Fuente: Autoría Propia
# Problema: 3 - Reabastecimiento de inventario
# ====================================================================

# Matriz de inventario: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
INVENTARIO = [
    ["ART-001", "Teclado Mecánico USB", 8, 15],
    ["ART-002", "Mouse Inalámbrico Óptico", 25, 20],
    ["ART-003", "Monitor LED 24 Pulgadas", 4, 10],
    ["ART-004", "Cable HDMI 2.0 (2m)", 12, 12],
    ["ART-005", "Memoria RAM DDR4 16GB", 3, 8]
]


def calcular_cantidad_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad exacta a solicitar para reabastecer un artículo.
    Si stock_actual < stock_minimo retorna (stock_minimo - stock_actual);
    en caso contrario retorna 0. Valida que no existan valores negativos.
    """
    if stock_actual < 0 or stock_minimo < 0:
        raise ValueError("Los valores de stock actual y mínimo no pueden ser negativos.")

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_informe_reabastecimiento(matriz_inventario: list) -> None:
    """
    Recorre la matriz de inventario, calcula la cantidad exacta a pedir
    para cada artículo e imprime el informe en consola con control de errores.
    """
    print("=" * 68)
    print("          INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 68)
    print(f"{'Código':<10} {'Nombre del Artículo':<28} {'Actual':<8} {'Mínimo':<8} {'A Pedir':<10}")
    print("-" * 68)

    for fila in matriz_inventario:
        try:
            codigo = str(fila[0])
            nombre = str(fila[1])
            stock_actual = int(fila[2])
            stock_minimo = int(fila[3])

            cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
            texto_pedido = f"{cantidad_pedir} und." if cantidad_pedir > 0 else "0"

            print(f"{codigo:<10} {nombre:<28} {stock_actual:<8} {stock_minimo:<8} {texto_pedido:<10}")

        except (IndexError, TypeError, ValueError) as error:
            print(f"Error al procesar el registro {fila}: {error}")

    print("=" * 68)


if __name__ == "__main__":
    generar_informe_reabastecimiento(INVENTARIO)