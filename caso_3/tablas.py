import os
import pandas as pd

os.makedirs("tablas", exist_ok=True)
sizes = ["911", "1229", "1658", "2039", "3023", "4081"]
procesos = [1, 2, 4, 8, 12]

df_base = pd.read_csv("results/mul_1_procesos.csv")
prom_base = df_base[sizes].mean()

for np in procesos:
    df = pd.read_csv(f"results/mul_{np}_procesos.csv")
    prom = df[sizes].mean()
    
    row_prom = pd.DataFrame([["Promedio"] + [round(prom[s], 7) for s in sizes]], columns=["Iteracion"] + sizes)
    df_out = pd.concat([df, row_prom], ignore_index=True)
    
    if np > 1:
        speedup = prom_base / prom
        row_sp = pd.DataFrame([["Speedup"] + [round(speedup[s], 9) for s in sizes]], columns=["Iteracion"] + sizes)
        df_out = pd.concat([df_out, row_sp], ignore_index=True)
        
    out_file = f"tablas/tabla_mul_{np}_procesos.csv"
    df_out.to_csv(out_file, index=False)
    print(f"Tabla generada: {out_file}")