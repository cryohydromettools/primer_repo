import matplotlib.pyplot as plt

# Datos
x = [1, 2, 3, 4, 5]
y = [2, 4, 3, 5, 7]

# Crear el gráfico
plt.figure(figsize=(8, 5))
plt.plot(x, y, marker='o', linestyle='-', linewidth=2)

# Personalización
plt.title("Gráfico de Línea")
plt.xlabel("Eje X")
plt.ylabel("Eje Y")
plt.grid(True)

plt.savefig("/home/lacrio/Documents/primer_repo/fig/figura1.png",
            dpi=300,
            bbox_inches="tight")