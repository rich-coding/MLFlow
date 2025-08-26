import matplotlib.pyplot as plt
import numpy as np

# Datos del experimento, extraídos de la tabla de la imagen
# Los datos están ordenados de menor a mayor MSE
data = {
    'params': [
        {'max_feat': 4, 'maxdepth': 6, 'num_trees': 200},
        {'max_feat': 4, 'maxdepth': 6, 'num_trees': 150},
        {'max_feat': 8, 'maxdepth': 8, 'num_trees': 250},
        {'max_feat': 8, 'maxdepth': 'None', 'num_trees': 500},
        {'max_feat': 3, 'maxdepth': 4, 'num_trees': 250},
        {'max_feat': 5, 'maxdepth': 6, 'num_trees': 150},
        {'max_feat': 8, 'maxdepth': 'None', 'num_trees': 100},
    ],
    'mse': [2310.5, 2858.8, 2959.1, 3004, 3072, 3113.8, 3688.1]
}

# Preparamos los datos para el gráfico
# Reemplazamos 'None' con un valor numérico para poder graficarlo, por ejemplo, 0
for p in data['params']:
    if p['maxdepth'] == 'None':
        p['maxdepth'] = 0

max_feat = [p['max_feat'] for p in data['params']]
maxdepth = [p['maxdepth'] for p in data['params']]
num_trees = [p['num_trees'] for p in data['params']]
mse = data['mse']

# Creamos un identificador para cada "run" o conjunto de parámetros
runs = [f'Run {i+1}' for i in range(len(mse))]

# Configuramos la figura y los ejes
fig, ax1 = plt.subplots(figsize=(12, 7))

# Graficamos el MSE en el eje primario
color = 'tab:blue'
ax1.set_xlabel('Conjunto de Parámetros (Run)', fontsize=12)
ax1.set_ylabel('MSE (Mean Squared Error)', color=color, fontsize=12)
ax1.bar(runs, mse, color=color, alpha=0.6, label='MSE')
ax1.tick_params(axis='y', labelcolor=color)

# Configuramos un segundo eje y para los parámetros, compartiendo el mismo eje x
ax2 = ax1.twinx()  
color = 'tab:red'
ax2.set_ylabel('Valores de Parámetros', color=color, fontsize=12)
ax2.tick_params(axis='y', labelcolor=color)

# Graficamos los parámetros como puntos
ax2.plot(runs, max_feat, 'o-', color='orange', label='max_feat', markersize=8)
ax2.plot(runs, maxdepth, 'o-', color='green', label='maxdepth', markersize=8)
ax2.plot(runs, num_trees, 'o-', color='purple', label='num_trees', markersize=8)

# Añadimos leyendas para ambos ejes y un título
lines_1, labels_1 = ax1.get_legend_handles_labels()
lines_2, labels_2 = ax2.get_legend_handles_labels()
ax1.legend(lines_1 + lines_2, labels_1 + labels_2, loc='upper left')

# Título y ajustes finales
plt.title('Relación entre Parámetros y MSE', fontsize=16, fontweight='bold')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()