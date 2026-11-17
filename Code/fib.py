#!/usr/bin/env python3
import argparse
import gc
import math
import time
from typing import List


def matrixProduct(A, B) -> List[List[int]]:
    return [
        [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
        [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]],
    ]


# Forma recursiva de calcular G(n) usando la relación de recurrencia
def fibGR(n, a=1, b=1) -> int:
    if n < 2:
        return n
    return a * fibGR(n - 1, a, b) + b * fibGR(n - 2, a, b)


# Forma iterativa de calcular G(n) usando la relación de recurrencia
def fibGI(n, a=1, b=1) -> int:
    if n < 2:
        return n
    i = 0  # G(0)
    j = 1  # G(1)
    for _ in range(2, n + 1):
        siguiente = a * j + b * i
        i = j  # El antiguo j pasa a ser el nuevo i (G(n-1))
        j = siguiente  # El nuevo valor pasa a ser j (G(n))
    return j


# Forma de calcular G(n) usando la exponenciación de matrices
def fibGM(n, a=1, b=1) -> List[List[int]]:
    A = [[0, b], [1, a]]
    if n == 0:
        return [[1, 0], [0, 1]]  # Matriz identidad
    elif n == 1:
        return A
    elif n % 2 == 0:
        half_power = fibGM(n // 2, a, b)
        return matrixProduct(half_power, half_power)
    else:
        return matrixProduct(A, fibGM(n - 1, a, b))


# Función centralizada de ejecución y cronometraje
def medir_algoritmo(algo: str, n: int, a: int = 1, b: int = 1, controlar_gc: bool = False) -> tuple[int, int]:
    if controlar_gc:
        gc.collect()
        gc.disable()
    try:
        inicio = time.perf_counter_ns()
        if algo == "rec":
            resultado = fibGR(n, a, b)
        elif algo == "iter":
            resultado = fibGI(n, a, b)
        elif algo == "mat":
            resultado = fibGM(n, a, b)[1][0]  # G(N) = M^N[1][0]
        else:
            raise ValueError(f"Algoritmo desconocido: {algo}")
        fin = time.perf_counter_ns()
    finally:
        if controlar_gc:
            gc.enable()
    return resultado, (fin - inicio)


# Función para calcular la cantidad de dígitos de un número sin convertirlo a string
def obtener_cantidad_digitos(val: int) -> int:
    if val == 0:
        return 1
    val = abs(val)
    d = int(val.bit_length() * math.log10(2)) + 1
    while 10**d <= val:
        d += 1
    while d > 1 and 10**(d - 1) > val:
        d -= 1
    return d


def main():
    parser = argparse.ArgumentParser(description="Calculadora optimizada de recurrencias G(n)")
    parser.add_argument("--algo", required=True, choices=["rec", "iter", "mat"], help="Algoritmo a utilizar")
    parser.add_argument("--n", required=True, type=int, help="Índice N del término G(N)")
    parser.add_argument("--a", type=int, default=1, help="Coeficiente a (por defecto 1)")
    parser.add_argument("--b", type=int, default=1, help="Coeficiente b (por defecto 1)")

    args = parser.parse_args()

    if args.n < 0:
        print("Error: N debe ser un entero no negativo.")
        return

    # Medir el tiempo exclusivamente del cálculo
    resultado, tiempo_ejecucion = medir_algoritmo(args.algo, args.n, args.a, args.b)

    # Procesar resultados cumpliendo las restricciones de tamaño
    ultimos_20 = resultado % (10**20)
    num_digitos = obtener_cantidad_digitos(resultado)

    # Salida requerida
    print(f"1. Posición N: {args.n}")
    print(f"2. Últimos 20 dígitos de G(N): {ultimos_20:020d}")
    print(f"   Cantidad total de dígitos de G(N): {num_digitos}")
    print(f"3. Tiempo de ejecución: {tiempo_ejecucion / 1e9:.6f} segundos")


if __name__ == "__main__":
    main()