matriz = [
    [1,2,3],
    [4,5,6]
]

# len(matriz) -> filas
# len(matriz[0]) -> columnas

# Recorrido por filas
for fila in range(len(matriz)):
    for columna in range(len(matriz[0])):
        print(f"matriz[{fila}][{columna}] = {matriz[fila][columna]}")

print("-"*30)
    
# Recorrido por columnas
for columna in range(len(matriz[0])):
    for fila in range(len(matriz)):
        print(f"matriz[{fila}][{columna}] = {matriz[fila][columna]}")