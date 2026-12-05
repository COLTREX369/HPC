#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

int main(int argc, char *argv[]) {
    if (argc < 2) return 1;
    long long N = atoll(argv[1]);
    long long hits = 0;
    unsigned int seed = 42;
    const double half_pi = M_PI / 2.0;

    struct timespec start, end;
    clock_gettime(CLOCK_MONOTONIC, &start);

    for (long long i = 0; i < N; i++) {
        double x = ((double)rand_r(&seed) / RAND_MAX) * 0.5;
        double theta = ((double)rand_r(&seed) / RAND_MAX) * half_pi;
        if (x <= 0.5 * sin(theta)) {
            hits++;
        }
    }

    double pi_est = (hits > 0) ? (2.0 * (double)N) / (double)hits : 0.0;
    clock_gettime(CLOCK_MONOTONIC, &end);
    double elapsed = (end.tv_sec - start.tv_sec) + (end.tv_nsec - start.tv_nsec) * 1e-9;

    printf("%.6f,%.8f\n", elapsed, pi_est);
    return 0;
}