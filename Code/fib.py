#!/usr/bin/env python3
import argparse
import time
import math
from typing import List

def matrixProduct(A, B) -> List[List[int]]:
    return [[A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
            [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]]

def fibGR(n, a = 1, b = 1) -> int:
    if n < 2:
        return n
    return a*fibGR(n - 1, a, b) + b*fibGR(n - 2, a, b)

def fibGI(n, a = 1, b = 1) -> int:
    if n < 2:
        return n
    else:
        i = 0  # G(0)
        j = 1  # G(1)
        for k in range(2, n + 1):
            j = a * j + b * i
            i = (j - b * i) / a
        return int(j)

def fibGM(n, a = 1, b = 1) -> List[List[int]]:
    A = [[0, b],[1, a]]
    if n == 0:
        return [[1, 0], [0, 1]]  # Identity matrix
    elif n == 1:
        return A
    elif n % 2 == 0:
        half_power = fibGM(n // 2, a, b)
        return matrixProduct(half_power, half_power)
    else:
        return matrixProduct(A, fibGM(n - 1, a, b))

def obtener_cantidad_digitos(val: int) -> int:
    """Calcula la cantidad de dígitos de forma matemática sin convertir a string."""
    if val == 0:
        return 1
    return math.floor(math.log10(abs(val))) + 1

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
    inicio = time.perf_counter_ns()
    
    if args.algo == "rec":
        resultado = fibGR(args.n, args.a, args.b)
    elif args.algo == "iter":
        resultado = fibGI(args.n, args.a, args.b)
    elif args.algo == "mat":
        resultado = fibGM(args.n, args.a, args.b)[1][0]  # G(N) = M^N[1][0]
        
    fin = time.perf_counter_ns()
    tiempo_ejecucion = fin - inicio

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