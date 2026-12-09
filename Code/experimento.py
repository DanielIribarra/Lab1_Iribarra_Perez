import csv
import math
import os
import platform
import statistics
import sys

ruta_actual = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ruta_actual)
sys.path.insert(0, os.path.abspath(os.path.join(ruta_actual, "..", "src")))

from fib import medir_algoritmo

A_PARAM = 1
B_PARAM = 2
REPETICIONES = 5

VALORES_REC = list(range(44))
VALORES_GEO = [100, 236, 556, 1310, 3089, 7282, 17166, 40469, 95405, 224914, 530229, 1250000]


def contar_ops_rec(n: int) -> tuple[int, int, int]:
    if n < 2:
        return 1, 0, 0
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    f_next = round((phi ** (n + 1)) / math.sqrt(5.0))
    internas = f_next - 1
    llamadas = 2 * f_next - 1
    return llamadas, internas, 2 * internas


def contar_ops_iter(n: int) -> tuple[int, int, int]:
    if n < 2:
        return 1, 0, 0
    iteraciones = n - 1
    return 1, iteraciones, 2 * iteraciones


def contar_ops_mat(n: int) -> tuple[int, int, int]:
    if n < 2:
        return 1, 0, 0
    productos_mat = (n.bit_length() - 1) + (n.bit_count() - 1)
    llamadas = 1 + productos_mat
    sumas = 4 * productos_mat
    mults = 8 * productos_mat
    return llamadas, sumas, mults


def main():
    carpeta_datos = os.path.abspath(os.path.join(ruta_actual, "..", "datos"))
    os.makedirs(carpeta_datos, exist_ok=True)

    print(f"Sistema: {platform.system()} {platform.release()} | Python: {platform.python_version()}")

    # Ejecuciones de calentamiento (warm-up)
    for _ in range(3):
        medir_algoritmo("iter", 500, A_PARAM, B_PARAM)
        medir_algoritmo("mat", 500, A_PARAM, B_PARAM)

    crudas = []
    resumen = []

    grupos = [
        ("rec", VALORES_REC, contar_ops_rec),
        ("iter", VALORES_GEO, contar_ops_iter),
        ("mat", VALORES_GEO, contar_ops_mat),
    ]

    for nombre, lista_n, func_ops in grupos:
        print(f"\n==================== ALGORITMO: {nombre.upper()} ====================")
        for val_n in lista_n:
            print(f"\n--- {nombre} | n = {val_n} (a={A_PARAM}, b={B_PARAM}) ---")
            tiempos = []
            for rep in range(1, REPETICIONES + 1):
                _, tiempo_ns = medir_algoritmo(nombre, val_n, A_PARAM, B_PARAM, controlar_gc=True)
                t = tiempo_ns / 1e9
                tiempos.append(t)
                crudas.append([nombre, val_n, rep, f"{t:.9f}"])
                print(f"  Repeticion {rep}/5: {t:.9f} s")

            llam, sumas, mults = func_ops(val_n)
            minimo = min(tiempos)
            mediana = statistics.median(tiempos)
            disp_rango = max(tiempos) - minimo
            disp_desv = statistics.stdev(tiempos)

            resumen.append([
                nombre,
                val_n,
                f"{minimo:.9f}",
                f"{mediana:.9f}",
                f"{disp_rango:.9f}",
                f"{disp_desv:.9f}",
                llam,
                sumas,
                mults,
            ])
            print(
                f"  => Minimo: {minimo:.9f} s | "
                f"Mediana: {mediana:.9f} s | "
                f"Dispersion (Rango): {disp_rango:.9f} s | "
                f"Dispersion (DesvEst): {disp_desv:.9f} s | "
                f"Ops(llam={llam}, sum={sumas}, mult={mults})"
            )

    with open(os.path.join(carpeta_datos, "mediciones.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["algoritmo", "n", "repeticion", "tiempo_s"])
        w.writerows(crudas)

    with open(os.path.join(carpeta_datos, "resumen_estadistico.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow([
            "algoritmo",
            "n",
            "minimo_s",
            "mediana_s",
            "dispersion_rango_s",
            "dispersion_desv_estandar_s",
            "llamadas",
            "sumas",
            "multiplicaciones",
        ])
        w.writerows(resumen)

    print("\nListo. Archivos guardados en datos/mediciones.csv y datos/resumen_estadistico.csv")


if __name__ == "__main__":
    main()