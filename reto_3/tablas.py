import pandas as pd
import os

os.makedirs("tablas", exist_ok=True)
PROCS = [3, 6, 12]

for alg in ["buffon", "dartboard"]:
    df_seq = pd.read_csv(f"results/{alg}_serial.csv")
    cols = [c for c in df_seq.columns if c != "Iteracion"]
    prom_seq = df_seq[cols].mean()

    # Guardar tabla serial con promedio
    df_seq_out = df_seq.copy()
    row_prom_seq = {"Iteracion": "Promedio"}
    for c in cols:
        row_prom_seq[c] = round(prom_seq[c], 6)
    df_seq_out = pd.concat([df_seq_out, pd.DataFrame([row_prom_seq])], ignore_index=True)
    df_seq_out.to_csv(f"tablas/tabla_{alg}_serial.csv", index=False)

    # Guardar tablas MPI con Promedio y Speedup
    for p in PROCS:
        df_mpi = pd.read_csv(f"results/{alg}_{p}_procesos.csv")
        prom_mpi = df_mpi[cols].mean()
        speedup = prom_seq / prom_mpi

        row_prom = {"Iteracion": "Promedio"}
        row_sp = {"Iteracion": "Speedup"}
        for c in cols:
            row_prom[c] = round(prom_mpi[c], 6)
            row_sp[c] = round(speedup[c], 4)

        df_out = pd.concat([df_mpi, pd.DataFrame([row_prom, row_sp])], ignore_index=True)
        df_out.to_csv(f"tablas/tabla_{alg}_{p}_procesos.csv", index=False)

print("Tablas procesadas guardadas en tablas/")