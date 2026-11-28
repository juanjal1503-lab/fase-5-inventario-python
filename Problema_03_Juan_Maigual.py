def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


# Cada fila contiene el código, el nombre, el stock actual y el mínimo.
inventario = [
    ["A001", "Guantes de nitrilo", 4, 10],
    ["A002", "Gasas estériles", 10, 10],
    ["A003", "Vendas elásticas", 12, 8],
    ["A004", "Tapabocas", 0, 15],
    ["A005", "Jeringas desechables", 19, 20],
]

print("Reabastecimiento de inventario")

for codigo, nombre, stock_actual, stock_minimo in inventario:
    cantidad = calcular_pedido(stock_actual, stock_minimo)
    print(f"{nombre}: {cantidad} unidades a pedir")