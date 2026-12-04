import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("graficas", exist_ok=True)
sizes = ["911", "1229", "1658", "2039", "3023", "4081"]
procesos = [12, 2, 4, 8]

plt.figure(figsize=(10, 6))
for np in procesos:
    df = pd.read_csv(f"tablas/tabla_mul_{np}_procesos.csv")
    sp = df[df["Iteracion"] == "Speedup"][sizes].iloc[0].astype(float)
    plt.plot(sizes, sp.values, marker="o", label=f"mul_{np}_procesos")

plt.title("Speedup comparado contra 1 proceso")
plt.xlabel("Tamaño de matriz")
plt.ylabel("Speedup (T1 / Tp)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("graficas/speedup_comparado.png", dpi=200)
print("Gráfica guardada: graficas/speedup_comparado.png")