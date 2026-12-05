import subprocess
import csv
import os

os.makedirs("results", exist_ok=True)

SIZES = [10000000, 50000000, 100000000, 200000000]
PROCS = [3, 6, 12]
REPS = 10

def run_cmd(cmd):
    res = subprocess.check_output(cmd, shell=True, text=True).strip()
    tiempo, pi_val = res.split(",")
    return float(tiempo), float(pi_val)

# 1. Versiones Seriales
for alg, binary in [("buffon", "./buffon_serial"), ("dartboard", "./dartboard_serial")]:
    filename = f"results/{alg}_serial.csv"
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Iteracion"] + [str(n) for n in SIZES])
        rows = [[r] for r in range(1, REPS + 1)]
        for n in SIZES:
            print(f"Ejecutando {alg}_serial con N={n}...")
            for r in range(REPS):
                t, pi_v = run_cmd(f"{binary} {n}")
                rows[r].append(round(t, 6))
        writer.writerows(rows)

# 2. Versiones Paralelas MPI (3 nodos)
for alg, binary in [("buffon", "./buffon_mpi"), ("dartboard", "./dartboard_mpi")]:
    for p in PROCS:
        filename = f"results/{alg}_{p}_procesos.csv"
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Iteracion"] + [str(n) for n in SIZES])
            rows = [[r] for r in range(1, REPS + 1)]
            for n in SIZES:
                print(f"Ejecutando {alg}_mpi P={p} procesos con N={n}...")
                for r in range(REPS):
                    cmd = f"mpirun --allow-run-as-root --hostfile /root/reto_3/hostfile --map-by node -np {p} {binary} {n}"
                    t, pi_v = run_cmd(cmd)
                    rows[r].append(round(t, 6))
            writer.writerows(rows)

print("Pruebas finalizadas. Resultados crudos guardados en results/")