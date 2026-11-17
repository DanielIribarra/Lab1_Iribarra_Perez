import os
import io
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

# Para el ajuste lineal en escala log-log, seleccionamos los datos a partir de n = 40469
it_asymp = iterativo[iterativo['n'] >= 40469]  # los dos desde 40469 para mostrar sin ruido su complejidad
mat_asymp = matricial[matricial['n'] >= 40469]  

m_it, b_it = np.polyfit(
    np.log10(it_asymp['n']), np.log10(it_asymp['mediana_s']), 1
)  
m_mat, b_mat = np.polyfit(
    np.log10(mat_asymp['n']), np.log10(mat_asymp['mediana_s']), 1
)  

n_fit = np.logspace(np.log10(40469), np.log10(1250000), 100)  
plt.loglog(
    n_fit,
    10 ** (m_it * np.log10(n_fit) + b_it),
    '--',
    color='navy',
    label=f'Ajuste Iterativo (m = {m_it:.2f})',
)  
plt.loglog(
    n_fit,
    10 ** (m_mat * np.log10(n_fit) + b_mat),
    '--',
    color='darkgreen',
    label=f'Ajuste Matricial (m = {m_mat:.2f})',
)  

print(f'Pendiente Iterativo: {m_it:.4f}')  
print(f'Pendiente Matricial: {m_mat:.4f}')  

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
plt.plot(
    rec['n'], rec['sumas'], marker='.', color='crimson', label='Recursivo (Sumas)'
)
plt.plot(
    iterativo['n'],
    iterativo['sumas'],
    marker='s',
    color='blue',
    label='Iterativo (Sumas)',
)
plt.plot(
    matricial['n'],
    matricial['sumas'],
    marker='^',
    color='green',
    label='Matricial (Sumas)',
)
plt.title('Actividad 7.3: Operaciones contadas vs n')
plt.xlabel('n')
plt.ylabel('Número de operaciones (Sumas)')
plt.yscale('log')
plt.legend()
plt.tight_layout()
guardar_figura_segura('grafico_3_operaciones.png')

# ==========================================
# 4. Tiempo medido dividido por el modelo teórico de bits
# ==========================================
plt.figure(figsize=(8, 5))
n_vals = iterativo['n']
t_vals = iterativo['mediana_s']
modelo_teorico = n_vals**2

plt.plot(
    n_vals,
    t_vals / modelo_teorico,
    marker='o',
    color='purple',
    linestyle='-',
    label='T(n) / n^2 (Iterativo)',
)
plt.title('Actividad 7.4: Validación del Modelo Teórico (Iterativo)')
plt.xlabel('n')
plt.ylabel('Tiempo / n^2 (Debe tender a una constante)')
plt.legend()
plt.tight_layout()
guardar_figura_segura('grafico_4_validacion_modelo.png')

print('¡Gráficos generados y guardados con éxito dentro de la carpeta datos!')