import io
import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Asegurarse de que la carpeta 'datos' exista en la ruta absoluta correcta
base_dir = os.path.dirname(os.path.abspath(__file__))
carpeta_datos = os.path.abspath(os.path.join(base_dir, '..', 'datos'))
os.makedirs(carpeta_datos, exist_ok=True)


def guardar_figura_segura(nombre_archivo):
    ruta = os.path.join(carpeta_datos, nombre_archivo)
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=300)
    plt.close()
    if os.path.exists(ruta):
        try:
            os.remove(ruta)
        except OSError:
            pass
    with open(ruta, 'wb') as f:
        f.write(buf.getvalue())


def calcular_r2(x, y, m, b):
    y_pred = m * x + b
    ss_res = np.sum((y - y_pred) ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    return 1 - (ss_res / ss_tot)


# Cargar el resumen estadístico usando ruta absoluta
csv_path = os.path.join(carpeta_datos, 'resumen_estadistico.csv')
resumen = pd.read_csv(csv_path)

# Separar los datos por algoritmo
rec = resumen[resumen['algoritmo'] == 'rec']
iterativo = resumen[resumen['algoritmo'] == 'iter']
matricial = resumen[resumen['algoritmo'] == 'mat']

# Configurar estilo general
plt.style.use(
    'seaborn-v0_8-whitegrid'
    if 'seaborn-v0_8-whitegrid' in plt.style.available
    else 'default'
)

# ==========================================
# 1. Tiempo vs. n del recursivo (Semilogarítmica)
# ==========================================
plt.figure(figsize=(8, 5))
plt.semilogy(
    rec['n'],
    rec['mediana_s'],
    marker='o',
    color='crimson',
    linestyle='-',
    label='Recursivo (Mediana)',
)

# Regresión lineal en escala semilogarítmica para el régimen asintótico (n >= 20)
rec_asymp = rec[rec['n'] >= 20]
m_rec, b_rec = np.polyfit(rec_asymp['n'], np.log10(rec_asymp['mediana_s']), 1)
r2_rec = calcular_r2(rec_asymp['n'], np.log10(rec_asymp['mediana_s']), m_rec, b_rec)

n_fit_rec = np.linspace(20, 43, 100)
plt.semilogy(
    n_fit_rec,
    10 ** (m_rec * n_fit_rec + b_rec),
    '--',
    color='darkred',
    label=f'Ajuste (n >= 20): log10(T) = {m_rec:.4f}n {b_rec:+.4f} (R² = {r2_rec:.4f})',
)

print(f'[7.1 Recursivo Semilog] m = {m_rec:.4f} | b = {b_rec:.4f} | R² = {r2_rec:.6f}')

plt.title('Actividad 7.1: Tiempo vs n (Algoritmo Recursivo - Semilog)')
plt.xlabel('n (Tamaño de entrada)')
plt.ylabel('Tiempo en segundos (Escala Log)')
plt.legend()
plt.tight_layout()
guardar_figura_segura('grafico_1_rec_semilog.png')

# ==========================================
# 2. Tiempo vs. n de iterativo y matricial (Log-Log)
# ==========================================
plt.figure(figsize=(8, 5))
plt.loglog(
    iterativo['n'],
    iterativo['mediana_s'],
    marker='s',
    color='blue',
    linestyle='-',
    label='Iterativo',
)
plt.loglog(
    matricial['n'],
    matricial['mediana_s'],
    marker='^',
    color='green',
    linestyle='-',
    label='Matricial',
)

# Ajuste lineal en escala log-log a partir de n = 40469
it_asymp = iterativo[iterativo['n'] >= 40469]
mat_asymp = matricial[matricial['n'] >= 40469]

m_it, b_it = np.polyfit(
    np.log10(it_asymp['n']), np.log10(it_asymp['mediana_s']), 1
)
r2_it = calcular_r2(
    np.log10(it_asymp['n']), np.log10(it_asymp['mediana_s']), m_it, b_it
)

m_mat, b_mat = np.polyfit(
    np.log10(mat_asymp['n']), np.log10(mat_asymp['mediana_s']), 1
)
r2_mat = calcular_r2(
    np.log10(mat_asymp['n']), np.log10(mat_asymp['mediana_s']), m_mat, b_mat
)

n_fit = np.logspace(np.log10(40469), np.log10(1250000), 100)
plt.loglog(
    n_fit,
    10 ** (m_it * np.log10(n_fit) + b_it),
    '--',
    color='navy',
    label=f'Ajuste Iter: log10(T) = {m_it:.2f}log10(n) {b_it:+.2f} (R² = {r2_it:.4f})',
)
plt.loglog(
    n_fit,
    10 ** (m_mat * np.log10(n_fit) + b_mat),
    '--',
    color='darkgreen',
    label=f'Ajuste Mat: log10(T) = {m_mat:.2f}log10(n) {b_mat:+.2f} (R² = {r2_mat:.4f})',
)

print(f'[7.2 Iterativo Log-Log] m = {m_it:.4f} | b = {b_it:.4f} | R² = {r2_it:.6f}')
print(f'[7.2 Matricial Log-Log] m = {m_mat:.4f} | b = {b_mat:.4f} | R² = {r2_mat:.6f}')

plt.title('Actividad 7.2: Tiempo vs n (Iterativo y Matricial - Log-Log)')
plt.xlabel('n (Escala Log)')
plt.ylabel('Tiempo en segundos (Escala Log)')
plt.legend()
plt.tight_layout()
guardar_figura_segura('grafico_2_iter_mat_loglog.png')

# ==========================================
# 3. Operaciones contadas vs. n para los tres algoritmos
# ==========================================
plt.figure(figsize=(9, 6))
rec_pos = rec[rec['n'] >= 2]
it_pos = iterativo[iterativo['n'] >= 2]
mat_pos = matricial[matricial['n'] >= 2]

plt.loglog(
    rec_pos['n'], rec_pos['sumas'], marker='.', color='crimson', label='Recursivo (Sumas)'
)
plt.loglog(
    it_pos['n'], it_pos['sumas'], marker='s', color='blue', label='Iterativo (Sumas)'
)
plt.loglog(
    mat_pos['n'], mat_pos['sumas'], marker='^', color='green', label='Matricial (Sumas)'
)

# Regresión de tendencia de potencia para el iterativo: S(n) = a * n^b
m_op, b_op = np.polyfit(np.log10(it_pos['n']), np.log10(it_pos['sumas']), 1)
coef_op = 10 ** b_op
r2_op = calcular_r2(np.log10(it_pos['n']), np.log10(it_pos['sumas']), m_op, b_op)

n_op_fit = np.logspace(np.log10(100), np.log10(1250000), 100)
plt.loglog(
    n_op_fit,
    coef_op * (n_op_fit ** m_op),
    '--',
    color='navy',
    label=f'Tendencia potencia Iter: S(n) = {coef_op:.2f} · n^{m_op:.2f} (R² = {r2_op:.4f})',
)

print(f'[7.3 Potencia Iterativo] S(n) = {coef_op:.4f} * n^{m_op:.4f} | R² = {r2_op:.6f}')

plt.title('Actividad 7.3: Operaciones contadas vs n (Escala Log-Log)')
plt.xlabel('n (Escala Log)')
plt.ylabel('Número de operaciones - Sumas (Escala Log)')
plt.legend()
plt.tight_layout()
guardar_figura_segura('grafico_3_operaciones.png')

# ==========================================
# 4. Tiempo medido dividido por el modelo teórico de bits (régimen asintótico n >= 40469)
# ==========================================
plt.figure(figsize=(8, 5))
it_val = iterativo[iterativo['n'] >= 40469]
n_vals = it_val['n']
t_vals = it_val['mediana_s']
razon = t_vals / (n_vals ** 2)

c_asint = np.mean(razon)

plt.plot(
    n_vals,
    razon,
    marker='o',
    color='purple',
    linestyle='-',
    label='T(n) / n^2 (Iterativo, n >= 40469)',
)
plt.axhline(
    c_asint,
    color='indigo',
    linestyle='--',
    label=f'Constante asintótica c ≈ {c_asint:.2e} s',
)

print(f'[7.4 Validación Bits] Constante asintótica c = {c_asint:.4e} s')

plt.title('Actividad 7.4: Validación del Modelo Teórico de Bits (Iterativo)')
plt.xlabel('n')
plt.ylabel('T(n) / n^2 (s)')
plt.ylim(0, max(razon) * 1.2)
plt.legend()
plt.tight_layout()
guardar_figura_segura('grafico_4_validacion_modelo.png')

print('¡Gráficos generados y guardados con éxito dentro de la carpeta datos!')  