#include <mpi.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {
    int rank, size;
    MPI_Init(&argc, &argv);
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    if (argc < 2) {
        if (rank == 0) fprintf(stderr, "Uso: %s <N>\n", argv[0]);
        MPI_Finalize();
        return 1;
    }

    int N = atoi(argv[1]);
    double *A = NULL;
    double *B = (double *)malloc((size_t)N * N * sizeof(double));
    double *C = NULL;

    int *sendcounts = (int *)malloc(size * sizeof(int));
    int *displs = (int *)malloc(size * sizeof(int));
    int base_rows = N / size;
    int rem_rows = N % size;
    int offset = 0;

    for (int i = 0; i < size; i++) {
        int rows = base_rows + (i < rem_rows ? 1 : 0);
        sendcounts[i] = rows * N;
        displs[i] = offset;
        offset += sendcounts[i];
    }

    int local_rows = base_rows + (rank < rem_rows ? 1 : 0);
    double *local_A = (double *)malloc((size_t)local_rows * N * sizeof(double));
    double *local_C = (double *)calloc((size_t)local_rows * N, sizeof(double));

    if (rank == 0) {
        A = (double *)malloc((size_t)N * N * sizeof(double));
        C = (double *)malloc((size_t)N * N * sizeof(double));
        srand(42);
        for (size_t i = 0; i < (size_t)N * N; i++) {
            A[i] = (double)(rand() % 10) / 10.0;
            B[i] = (double)(rand() % 10) / 10.0;
        }
    }

    MPI_Barrier(MPI_COMM_WORLD);
    double t_start = MPI_Wtime();

    MPI_Scatterv(A, sendcounts, displs, MPI_DOUBLE, local_A, local_rows * N, MPI_DOUBLE, 0, MPI_COMM_WORLD);
    MPI_Bcast(B, N * N, MPI_DOUBLE, 0, MPI_COMM_WORLD);

    for (int i = 0; i < local_rows; i++) {
        for (int k = 0; k < N; k++) {
            double aik = local_A[(size_t)i * N + k];
            for (int j = 0; j < N; j++) {
                local_C[(size_t)i * N + j] += aik * B[(size_t)k * N + j];
            }
        }
    }

    MPI_Gatherv(local_C, local_rows * N, MPI_DOUBLE, C, sendcounts, displs, MPI_DOUBLE, 0, MPI_COMM_WORLD);

    MPI_Barrier(MPI_COMM_WORLD);
    double t_end = MPI_Wtime();

    if (rank == 0) {
        printf("%.7f\n", t_end - t_start);
        free(A);
        free(C);
    }

    free(B);
    free(local_A);
    free(local_C);
    free(sendcounts);
    free(displs);

    MPI_Finalize();
    return 0;
}