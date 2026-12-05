#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <mpi.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

int main(int argc, char *argv[]) {
    int rank, size;
    long long N = 0;

    MPI_Init(&argc, &argv);
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    if (rank == 0) {
        if (argc < 2) MPI_Abort(MPI_COMM_WORLD, 1);
        N = atoll(argv[1]);
    }

    MPI_Barrier(MPI_COMM_WORLD);
    double start_time = MPI_Wtime();

    MPI_Bcast(&N, 1, MPI_LONG_LONG, 0, MPI_COMM_WORLD);

    long long local_N = (N / size) + (rank < (N % size) ? 1 : 0);
    long long local_hits = 0, total_hits = 0;
    unsigned int seed = 1337u + (unsigned int)(rank * 7919);
    const double half_pi = M_PI / 2.0;

    for (long long i = 0; i < local_N; i++) {
        double x = ((double)rand_r(&seed) / RAND_MAX) * 0.5;
        double theta = ((double)rand_r(&seed) / RAND_MAX) * half_pi;
        if (x <= 0.5 * sin(theta)) {
            local_hits++;
        }
    }

    MPI_Reduce(&local_hits, &total_hits, 1, MPI_LONG_LONG, MPI_SUM, 0, MPI_COMM_WORLD);

    double local_elapsed = MPI_Wtime() - start_time;
    double max_elapsed = 0.0;
    MPI_Reduce(&local_elapsed, &max_elapsed, 1, MPI_DOUBLE, MPI_MAX, 0, MPI_COMM_WORLD);

    if (rank == 0) {
        double pi_est = (total_hits > 0) ? (2.0 * (double)N) / (double)total_hits : 0.0;
        printf("%.6f,%.8f\n", max_elapsed, pi_est);
    }

    MPI_Finalize();
    return 0;
}