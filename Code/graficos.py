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
# 4. Tiempo medido dividido por el modelo teórico
# ==========================================
plt.figure(figsize=(8, 5))
n_vals = iterativo['n']
t_vals = iterativo['mediana_s']
modelo_teorico = n_vals

plt.plot(
    n_vals,
    t_vals / modelo_teorico,
    marker='o',
    color='purple',
    linestyle='-',
    label='T(n) / n (Iterativo)',
)
plt.title('Actividad 7.4: Validación del Modelo Teórico (Iterativo)')
plt.xlabel('n')
plt.ylabel('Tiempo / n (Debe tender a una constante)')
plt.legend()
plt.tight_layout()
guardar_figura_segura('grafico_4_validacion_modelo.png')

print('¡Gráficos generados y guardados con éxito dentro de la carpeta datos!')