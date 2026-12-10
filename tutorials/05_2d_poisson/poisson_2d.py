#!/usr/bin/env python3
"""Tutorial 5: 2D Poisson Equation — Jacobi vs. Red-Black SOR Solver."""
import os
import time
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

DIR = os.path.dirname(os.path.abspath(__file__))

N = 128
x = np.linspace(0.0, 1.0, N)
y = np.linspace(0.0, 1.0, N)
dx = x[1] - x[0]
X, Y = np.meshgrid(x, y, indexing='ij')

# Smooth dipole charge distribution rho(x, y)
rho = (
    80.0 * np.exp(-((X - 0.35)**2 + (Y - 0.50)**2) / (2 * 0.07**2))
    - 80.0 * np.exp(-((X - 0.65)**2 + (Y - 0.50)**2) / (2 * 0.07**2))
)

def residual_l2(phi):
    lap = (phi[2:, 1:-1] + phi[:-2, 1:-1] + phi[1:-1, 2:] + phi[1:-1, :-2] - 4.0 * phi[1:-1, 1:-1]) / (dx**2)
    r = lap - rho[1:-1, 1:-1]
    return float(np.sqrt(np.mean(r**2)))

tol = 1e-6
max_iter = 20000

# 1. Jacobi (vectorized)
phi_jac = np.zeros((N, N), dtype=np.float64)
res_jac = []
t0 = time.perf_counter()
for it in range(1, max_iter + 1):
    phi_new = phi_jac.copy()
    phi_new[1:-1, 1:-1] = 0.25 * (
        phi_jac[2:, 1:-1] + phi_jac[:-2, 1:-1]
        + phi_jac[1:-1, 2:] + phi_jac[1:-1, :-2]
        - (dx**2) * rho[1:-1, 1:-1]
    )
    phi_jac = phi_new
    if it % 20 == 0 or it == 1:
        r = residual_l2(phi_jac)
        res_jac.append((it, r))
        if r < tol:
            break
dt_jac = time.perf_counter() - t0
it_jac = res_jac[-1][0]
print(f"Jacobi: iters={it_jac}, final_res={res_jac[-1][1]:.3e}, time={dt_jac:.3f} s")

# 2. Red-Black SOR (vectorized, optimal omega)
omega = 2.0 / (1.0 + np.sin(np.pi / (N - 1)))
phi_sor = np.zeros((N, N), dtype=np.float64)
ii, jj = np.meshgrid(np.arange(1, N - 1), np.arange(1, N - 1), indexing='ij')
red = ((ii + jj) % 2) == 0
black = ~red

res_sor = []
t0 = time.perf_counter()
for it in range(1, max_iter + 1):
    # Red sweep
    rhs_r = 0.25 * (
        phi_sor[2:, 1:-1] + phi_sor[:-2, 1:-1]
        + phi_sor[1:-1, 2:] + phi_sor[1:-1, :-2]
        - (dx**2) * rho[1:-1, 1:-1]
    )
    phi_sor[1:-1, 1:-1][red] = (1.0 - omega) * phi_sor[1:-1, 1:-1][red] + omega * rhs_r[red]
    # Black sweep
    rhs_b = 0.25 * (
        phi_sor[2:, 1:-1] + phi_sor[:-2, 1:-1]
        + phi_sor[1:-1, 2:] + phi_sor[1:-1, :-2]
        - (dx**2) * rho[1:-1, 1:-1]
    )
    phi_sor[1:-1, 1:-1][black] = (1.0 - omega) * phi_sor[1:-1, 1:-1][black] + omega * rhs_b[black]

    if it % 10 == 0 or it == 1:
        r = residual_l2(phi_sor)
        res_sor.append((it, r))
        if r < tol:
            break
dt_sor = time.perf_counter() - t0
it_sor = res_sor[-1][0]
print(f"SOR (omega={omega:.4f}): iters={it_sor}, final_res={res_sor[-1][1]:.3e}, time={dt_sor:.3f} s")

# Electric field E = -grad(phi)
dphi_dx, dphi_dy = np.gradient(phi_sor, dx, dx)
Ex, Ey = -dphi_dx, -dphi_dy

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.6), dpi=300, gridspec_kw={'width_ratios': [1.25, 1.0]})
fig.patch.set_facecolor('#ffffff')

# Left: 2D Heatmap + Contours + Streamlines
# Note: imshow/streamplot expect [y, x] orientation, so transpose X, Y, phi_sor
im = ax1.imshow(phi_sor.T, origin='lower', extent=[0, 1, 0, 1], cmap='RdBu_r', aspect='equal')
cbar = fig.colorbar(im, ax=ax1, fraction=0.046, pad=0.04)
cbar.set_label('Potential $\\phi(x, y)$', fontsize=9.5, fontweight='bold')
ax1.contour(X.T, Y.T, phi_sor.T, levels=12, colors='#1E293B', linewidths=0.6, alpha=0.55)
ax1.streamplot(x, y, Ex.T, Ey.T, color='#0F172A', density=0.9, linewidth=0.7, arrowsize=0.9)
ax1.set_xlabel('$x$', fontsize=10.5, fontweight='bold', color='#1E293B')
ax1.set_ylabel('$y$', fontsize=10.5, fontweight='bold', color='#1E293B')
ax1.set_title('2D Potential $\\phi(x,y)$ & Electric Field $\\mathbf{E}=-\\nabla\\phi$', fontsize=11, fontweight='bold', color='#1B365D')

# Right: Convergence Curve
ax2.semilogy([p[0] for p in res_jac], [p[1] for p in res_jac], color='#DC2626', lw=2.0, label=f'Jacobi ({it_jac} iters, {dt_jac:.2f} s)')
ax2.semilogy([p[0] for p in res_sor], [p[1] for p in res_sor], color='#1B365D', lw=2.2, label=f'Red-Black SOR ({it_sor} iters, {dt_sor:.2f} s)')
ax2.axhline(tol, color='#059669', ls='--', lw=1.2, label='Target Tolerance ($10^{-6}$)')
ax2.set_xlabel('Iteration', fontsize=10.5, fontweight='bold', color='#1E293B')
ax2.set_ylabel('$L_2$ Residual $\\|\\nabla^2\\phi - \\rho\\|_2$', fontsize=10.5, fontweight='bold', color='#1E293B')
ax2.set_title('Iterative Solver Convergence', fontsize=11, fontweight='bold', color='#1B365D')
ax2.grid(True, which='both', linestyle='--', alpha=0.35, color='#CBD5E1')
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
ax2.legend(loc='upper right', fontsize=8.5, frameon=True, facecolor='#F8FAFC')

plt.tight_layout()
out_png = os.path.join(DIR, "poisson_2d.png")
plt.savefig(out_png, dpi=300)
print(f"Saved {out_png}")
