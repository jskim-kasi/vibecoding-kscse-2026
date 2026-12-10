#!/usr/bin/env python3
"""Tutorial 2: FP32 Matrix-Matrix Multiplication Scaling (N = 32 to 512)."""
import os
import re
import time
import shutil
import subprocess
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

DIR = os.path.dirname(os.path.abspath(__file__))
c_src = os.path.join(DIR, "gemm_bench.c")
c_bin = os.path.join(DIR, "gemm_bench")

Ns = [32, 64, 128, 256, 512]
compiler = shutil.which("gcc") or shutil.which("clang")
has_c = compiler is not None
if has_c:
    subprocess.run([compiler, "-O3", "-march=native", c_src, "-lm", "-o", c_bin], check=True)
else:
    print("No C compiler (gcc/clang) found; skipping C benchmark.")


def gemm_pure_python(A_list, B_list, N):
    """Triple-loop pure Python matrix multiplication (ikj order)."""
    C = [[0.0] * N for _ in range(N)]
    for i in range(N):
        ai = A_list[i]
        ci = C[i]
        for k in range(N):
            aik = ai[k]
            bk = B_list[k]
            for j in range(N):
                ci[j] += aik * bk[j]
    return C


results = {}

for N in Ns:
    flops = 2.0 * (N ** 3)  # N^2 output elements x ~2N FLOPs per dot product

    # 1. NumPy / BLAS (FP32)
    rng = np.random.default_rng(42)
    A = rng.standard_normal((N, N), dtype=np.float32)
    B = rng.standard_normal((N, N), dtype=np.float32)
    _ = A @ B  # warmup
    blas_reps = 500 if N <= 64 else (100 if N <= 128 else 20)
    best_blas = 1e9
    for _ in range(5):
        t0 = time.perf_counter()
        for _ in range(blas_reps):
            C_blas = A @ B
        best_blas = min(best_blas, (time.perf_counter() - t0) / blas_reps)
    gf_blas = flops / best_blas / 1e9

    # 2. Pure Python (triple loop)
    A_list = A.tolist()
    B_list = B.tolist()
    py_reps = 20 if N <= 32 else (5 if N <= 64 else 1)
    t0 = time.perf_counter()
    for _ in range(py_reps):
        C_py = gemm_pure_python(A_list, B_list, N)
    dt_py = (time.perf_counter() - t0) / py_reps
    gf_py = flops / dt_py / 1e9

    max_diff_py = float(np.max(np.abs(np.array(C_py, dtype=np.float32) - C_blas)))
    assert max_diff_py < 5e-3, f"Pure Python vs BLAS diff too large: {max_diff_py}"

    entry = {
        "py_s": dt_py,
        "py_gf": gf_py,
        "blas_s": best_blas,
        "blas_gf": gf_blas,
        "max_diff_py": max_diff_py,
    }

    # 3. Optional C benchmark (Naive -O3)
    if has_c:
        out = subprocess.check_output([c_bin, str(N)], text=True).strip()
        m = dict(re.findall(r"(\w+)=([0-9.eE+-]+)", out))
        entry["c_naive_gf"] = float(m["naive_gflops"])
        entry["c_err"] = float(m["max_err"])
        assert entry["c_err"] < 1e-4, f"C analytical check failed: {entry['c_err']}"

    results[N] = entry
    c_msg = f"C-naive={entry['c_naive_gf']:.2f}, " if has_c else ""
    print(f"N={N:4d} | FLOPs={flops:.3e} | Python={gf_py:.4f} ({dt_py:.4f}s) | "
          f"{c_msg}NumPy={gf_blas:.2f} GFLOP/s | max_diff_py={max_diff_py:.2e}", flush=True)

# Single-Panel Visualization: FP32 GEMM Performance vs. Matrix Size N
fig, ax = plt.subplots(figsize=(8.6, 4.7), dpi=300)
fig.patch.set_facecolor('#ffffff')
ax.set_facecolor('#ffffff')

n_arr = np.array(Ns)
ax.semilogy(n_arr, [results[n]["py_gf"] for n in Ns], marker='D', lw=2.3, ms=7.5,
            color='#7C3AED', label='Pure Python (triple loop)')
if has_c:
    ax.semilogy(n_arr, [results[n]["c_naive_gf"] for n in Ns], marker='o', lw=2.3, ms=7.5,
                color='#DC2626', label='C Naive (-O3)')
ax.semilogy(n_arr, [results[n]["blas_gf"] for n in Ns], marker='^', lw=2.5, ms=8.5,
            color='#059669', label='NumPy / BLAS (FP32)')

# Direct endpoint annotations at N=512
py_512 = results[512]["py_gf"]
blas_512 = results[512]["blas_gf"]
ax.annotate(f"{py_512:.3f} GFLOP/s", xy=(512, py_512), xytext=(310, py_512 * 2.4),
            fontsize=9.0, fontweight='bold', color='#7C3AED',
            arrowprops=dict(arrowstyle='->', color='#7C3AED', lw=1.0))
if has_c:
    c_512 = results[512]["c_naive_gf"]
    ax.annotate(f"{c_512:.2f} GFLOP/s", xy=(512, c_512), xytext=(310, c_512 * 2.2),
                fontsize=9.0, fontweight='bold', color='#DC2626',
                arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.0))
ax.annotate(f"{blas_512:.1f} GFLOP/s", xy=(512, blas_512), xytext=(290, blas_512 * 0.42),
            fontsize=9.2, fontweight='bold', color='#059669',
            arrowprops=dict(arrowstyle='->', color='#059669', lw=1.0))

ax.set_xscale('log', base=2)
ax.set_xticks(Ns)
ax.set_xticklabels([str(n) for n in Ns], fontsize=10, fontweight='bold')
ax.set_xlim(26, 620)
ax.set_ylim(0.01, max(blas_512 * 2.5, 400.0))
ax.set_xlabel('Matrix Size $N$  ($N \\times N$, FP32, $W = 2N^3$ FLOPs)', fontsize=11, fontweight='bold', color='#1E293B')
ax.set_ylabel('Performance (GFLOP/s)', fontsize=11, fontweight='bold', color='#1E293B')
ax.set_title('FP32 Matrix-Matrix Multiplication Scaling ($N = 32$ to $512$)', fontsize=12.5, fontweight='bold', color='#1B365D', pad=10)
ax.grid(True, which='both', linestyle='--', alpha=0.35, color='#CBD5E1')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.legend(loc='upper left', fontsize=9.2, frameon=True, facecolor='#F8FAFC', edgecolor='#CBD5E1')

plt.tight_layout()
out_png = os.path.join(DIR, "gemm_scaling.png")
plt.savefig(out_png, dpi=300)
plt.close(fig)
print("Saved:", out_png)
