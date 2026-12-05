import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("graficas", exist_ok=True)
PROCS = [3, 6, 12]

for alg, titulo in [("buffon", "Aguja de Buffon"), ("dartboard", "Tablero de Dardos (Dartboard)")]:
    df_seq = pd.read_csv(f"tablas/tabla_{alg}_serial.csv")
    cols = [c for c in df_seq.columns if c != "Iteracion"]
    N_vals = [int(c) for c in cols]
    t_seq = df_seq[df_seq["Iteracion"] == "Promedio"][cols].values.flatten()

    # 1. Gráfica de Tiempos Promedio
    plt.figure(figsize=(8, 5))
    plt.plot(N_vals, t_seq, marker="o", linewidth=2, label="Serial (1 proceso)")
    for p in PROCS:
        df_p = pd.read_csv(f"tablas/tabla_{alg}_{p}_procesos.csv")
        t_p = df_p[df_p["Iteracion"] == "Promedio"][cols].values.flatten()
        plt.plot(N_vals, t_p, marker="s", linewidth=2, label=f"MPI ({p} procesos - 3 nodos)")
    plt.title(f"Tiempo de Ejecución Promedio - {titulo}")
    plt.xlabel("Número de muestras (N)")
    plt.ylabel("Tiempo promedio (s)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"graficas/{alg}_tiempos.png", dpi=300)
    plt.close()

    # 2. Gráfica de Speedup
    plt.figure(figsize=(8, 5))
    for p in PROCS:
        df_p = pd.read_csv(f"tablas/tabla_{alg}_{p}_procesos.csv")
        sp = df_p[df_p["Iteracion"] == "Speedup"][cols].values.flatten()
        plt.plot(N_vals, sp, marker="o", linewidth=2, label=f"MPI ({p} procesos - 3 nodos)")
    plt.title(f"Speedup vs Serial - {titulo}")
    plt.xlabel("Número de muestras (N)")
    plt.ylabel("Speedup (T_serial / T_MPI)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"graficas/{alg}_speedup.png", dpi=300)
    plt.close()

print("Gráficas PNG generadas en graficas/")