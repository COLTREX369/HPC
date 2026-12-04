import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("graficas", exist_ok=True)
sizes = ["911", "1229", "1658", "2039", "3023", "4081"]
procesos = [4, 8, 12, 1, 2]

plt.figure(figsize=(10, 6))
for np in procesos:
    df = pd.read_csv(f"tablas/tabla_mul_{np}_procesos.csv")
    prom = df[df["Iteracion"] == "Promedio"][sizes].iloc[0].astype(float)
    plt.plot(sizes, prom.values, marker="o", label=f"mul_{np}_procesos")

plt.title("Comparación de tiempos por número de procesos")
plt.xlabel("Tamaño de matriz")
plt.ylabel("Tiempo promedio (s)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("graficas/tiempos_comparados.png", dpi=200)
print("Gráfica guardada: graficas/tiempos_comparados.png")