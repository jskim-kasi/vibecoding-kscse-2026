#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static void gemm_naive(int N, const float * restrict A, const float * restrict B, float * restrict C) {
    for (int i = 0; i < N; ++i) {
        for (int j = 0; j < N; ++j) {
            float s = 0.0f;
            for (int k = 0; k < N; ++k) {
                s += A[i * N + k] * B[k * N + j];
            }
            C[i * N + j] = s;
        }
    }
}

/* Analytical check: A[i,k] = (i+1)*0.01, B[k,j] = (j+1)*0.01 => exact C[i,j] = N*(i+1)*(j+1)*1e-4 */
static float verify_analytical(int N) {
    size_t sz = (size_t)N * N;
    float *A = (float *)malloc(sz * sizeof(float));
    float *B = (float *)malloc(sz * sizeof(float));
    float *C = (float *)malloc(sz * sizeof(float));
    for (int i = 0; i < N; ++i) {
        for (int k = 0; k < N; ++k) A[i * N + k] = (float)(i + 1) * 0.01f;
    }
    for (int k = 0; k < N; ++k) {
        for (int j = 0; j < N; ++j) B[k * N + j] = (float)(j + 1) * 0.01f;
    }
    gemm_naive(N, A, B, C);
    float max_err = 0.0f;
    for (int i = 0; i < N; ++i) {
        for (int j = 0; j < N; ++j) {
            float exact = (float)N * (float)(i + 1) * (float)(j + 1) * 1e-4f;
            float err = fabsf(C[i * N + j] - exact);
            if (err > max_err) max_err = err;
        }
    }
    free(A); free(B); free(C);
    return max_err;
}

int main(int argc, char **argv) {
    int N = (argc > 1) ? atoi(argv[1]) : 512;
    size_t sz = (size_t)N * N;
    float *A = (float *)aligned_alloc(64, sz * sizeof(float));
    float *B = (float *)aligned_alloc(64, sz * sizeof(float));
    float *C = (float *)aligned_alloc(64, sz * sizeof(float));

    for (size_t i = 0; i < sz; ++i) {
        A[i] = sinf((float)(i % 97) * 0.1f);
        B[i] = cosf((float)(i % 89) * 0.1f);
    }

    int reps = (N <= 64) ? 200 : ((N <= 128) ? 40 : ((N <= 256) ? 10 : 3));
    gemm_naive(N, A, B, C); // warmup
    double best_s = 1e9;
    for (int t = 0; t < 3; ++t) {
        double t0 = now_sec();
        for (int r = 0; r < reps; ++r) {
            gemm_naive(N, A, B, C);
        }
        double dt = (now_sec() - t0) / (double)reps;
        if (dt < best_s) best_s = dt;
    }

    volatile float sink = C[sz / 2];
    (void)sink;

    double flops = 2.0 * (double)N * N * N;
    double gf_naive = flops / best_s / 1e9;
    float max_err = verify_analytical(N < 64 ? N : 64);

    printf("N=%d naive_s=%.6f naive_gflops=%.4f max_err=%.3e\n",
           N, best_s, gf_naive, max_err);

    free(A); free(B); free(C);
    return 0;
}
