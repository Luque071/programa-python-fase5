# Matriz de artículos
inventario = [
    ["A001", "Teclado", 3, 10],
    ["A002", "Mouse", 15, 10],
    ["A003", "Monitor", 2, 5],
    ["A004", "Memoria USB", 20, 15],
    ["A005", "Audifonos", 1, 8]
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar lista de pedidos
print("LISTA DE PEDIDOS")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("-----------------------------")
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
