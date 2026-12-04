import os
import csv
import subprocess

os.makedirs("results", exist_ok=True)
matrices = [911, 1229, 1658, 2039, 3023, 4081]
procesos = [1, 2, 4, 8, 12]
iteraciones = 10

for np in procesos:
    out_csv = f"results/mul_{np}_procesos.csv"
    print(f"=== Ejecutando pruebas con {np} proceso(s) -> {out_csv} ===")
    with open(out_csv, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Iteracion"] + [str(m) for m in matrices])
        for it in range(1, iteraciones + 1):
            fila = [it]
            for n in matrices:
                cmd = [
                    "mpirun", "--allow-run-as-root",
                    "--hostfile", "/root/caso_3/hostfile",
                    "--map-by", "node",
                    "-np", str(np), "./mul_mat", str(n)
                ]
                res = subprocess.check_output(cmd, text=True).strip()
                fila.append(res)
            writer.writerow(fila)
            f.flush()
            print(f"  Iteración {it}/10 completada: {fila[1:]}")