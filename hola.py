import os
import matplotlib.pyplot as plt

# Directorio actual
current_dir = os.getcwd()

# Crear la carpeta "fig" si no existe
fig_dir = os.path.join(current_dir, "fig")
os.makedirs(fig_dir, exist_ok=True)

# Datos
x = [1, 2, 3, 4, 5]
y = [2, 4, 3, 5, 7]

plt.figure(figsize=(8, 5))
plt.plot(x, y, marker='o')

plt.title("Gráfico de Línea")
plt.xlabel("Eje X")
plt.ylabel("Eje Y")
plt.grid(True)

# Guardar la figura
plt.savefig(os.path.join(fig_dir, "figura1.png"),
            dpi=300,
            bbox_inches="tight")

plt.show()