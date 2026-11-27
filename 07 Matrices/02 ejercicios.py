import random

def crear_matriz_ceros(filas: int, columnas: int) -> list:
    # matriz = []
    # for fila in range(filas):
    #     matriz.append([0] * columnas)
    # return matriz
    return [[0 for col in range(columnas)] for fila in range(filas)]

def crear_matriz_aleatoria(filas: int, columnas: int) -> list:
    # matriz = crear_matriz_ceros(filas, columnas)
    # for fila in range(len(matriz)):
    #     for col in range(len(matriz[0])):
    #         matriz[fila][col] = random.randint(0,100)
    # return matriz
    return [[random.randint(0,100) for c in range(columnas)] for f in range(filas)]

def dimensiones_matriz(matriz: list) -> tuple:
    return len(matriz), len(matriz[0])

def comparación_dimensiones(matriz1: list, matriz2: list) -> bool:
    return dimensiones_matriz(matriz1) == dimensiones_matriz(matriz2)

def suma_filas(matriz: list) -> list:
    resultado = []
    for fila in range(len(matriz)):
        suma = 0
        for col in range(len(matriz[0])):
            suma += matriz[fila][col]
        resultado.append(suma)
    return resultado

def suma_columnas(matriz: list) -> list:
    resultado = []
    for col in range(len(matriz[0])):
        suma = 0
        for fila in range(len(matriz)):
            suma += matriz[fila][col]
        resultado.append(suma)
    return resultado

def multiplicación_estándar(matriz1: list, matriz2: list) -> list:
    if len(matriz1[0]) != len(matriz2):
        return False
    resultado = crear_matriz_ceros(len(matriz1), len(matriz2[0]))
    for fila in range(len(resultado)):
        for col in range(len(resultado[0])):
            suma = 0
            for i in range(len(matriz2)):
                suma += matriz1[fila][i] * matriz2[i][col]
            resultado[fila][col]  = suma
    return resultado

A = [[1,2,3],[4,5,6]]
B = [[9,8],[7,6],[5,4]]
C = multiplicación_estándar(A,B)
print(C)

# matriz = [
#     [1,7,3],
#     [2,4,9]
# ]
# print(suma_filas(matriz))
# print(suma_columnas(matriz))

# matriz = crear_matriz_ceros(3,2)
# print(matriz)
# matriz[0][1] = 1
# print(matriz)
# matriz = crear_matriz_aleatoria(2,3)
# print(matriz)