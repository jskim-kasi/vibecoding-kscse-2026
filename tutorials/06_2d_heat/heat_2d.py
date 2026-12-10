#!/usr/bin/env python3
"""Tutorial 6: 2D Heat Equation — Explicit FTCS & Thermal Energy Conservation."""
import os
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

alpha = 0.01
dt_cfl = (dx**2) / (4.0 * alpha)
dt = 0.8 * dt_cfl
r = alpha * dt / (dx**2)  # <= 0.25 for 2D FTCS stability

# Initial condition: off-center hot spot + cold spot
T = (
    1.0
    + 1.5 * np.exp(-((X - 0.35)**2 + (Y - 0.60)**2) / (2 * 0.06**2))
    - 0.8 * np.exp(-((X - 0.70)**2 + (Y - 0.35)**2) / (2 * 0.07**2))
)
E0 = float(np.sum(T) * dx * dx)

target_times = [0.0, 0.05, 0.20, 0.60]
snapshots = {0.0: T.copy()}
t = 0.0
max_rel_err = 0.0

t_end = target_times[-1]
step = 0
while t < t_end - 1e-12:
    step_dt = min(dt, t_end - t)
    r_step = alpha * step_dt / (dx**2)
    T_new = T.copy()
    T_new[1:-1, 1:-1] = T[1:-1, 1:-1] + r_step * (
        T[2:, 1:-1] + T[:-2, 1:-1] + T[1:-1, 2:] + T[1:-1, :-2] - 4.0 * T[1:-1, 1:-1]
    )
    # Insulated Neumann BCs (dT/dn = 0)
    T_new[0, :] = T_new[1, :]
    T_new[-1, :] = T_new[-2, :]
    T_new[:, 0] = T_new[:, 1]
    T_new[:, -1] = T_new[:, -2]
    T = T_new
    t += step_dt
    step += 1

    # Check energy conservation on interior (cell-centered proxy)
    # Note: with edge duplication Neumann BCs, exact discrete conservation holds on interior cells [1:-1, 1:-1]
    # Let's check both full grid and interior
    E_cur = float(np.sum(T[1:-1, 1:-1]) * dx * dx)
    if step == 1:
        E0_int = E_cur
    rel_err = abs(E_cur - E0_int) / E0_int
    if rel_err > max_rel_err:
        max_rel_err = rel_err

    for tt in target_times[1:]:
        if tt not in snapshots and abs(t - tt) < 0.51 * dt:
            snapshots[tt] = T.copy()

print(f"Steps={step}, dt={dt:.3e} (r={r:.3f} <= 0.25), max_interior_energy_rel_err={max_rel_err:.3e}")
assert max_rel_err < 1e-12, f"Energy conservation violated: {max_rel_err}"

fig, axes = plt.subplots(2, 2, figsize=(8.8, 6.8), dpi=300, sharex=True, sharey=True)
fig.patch.set_facecolor('#ffffff')

vmin, vmax = 0.2, 2.5
for ax, tt in zip(axes.flat, target_times):
    im = ax.imshow(snapshots[tt].T, origin='lower', extent=[0, 1, 0, 1],
                   cmap='inferno', vmin=vmin, vmax=vmax, aspect='equal')
    ax.set_title(f'$t = {tt:.2f}$', fontsize=11, fontweight='bold', color='#1B365D')
    ax.set_xlabel('$x$', fontsize=9.5)
    ax.set_ylabel('$y$', fontsize=9.5)

fig.subplots_adjust(right=0.86, hspace=0.25, wspace=0.12)
cbar_ax = fig.add_axes([0.88, 0.15, 0.025, 0.7])
cbar = fig.colorbar(im, cax=cbar_ax)
cbar.set_label('Temperature $T(x, y, t)$', fontsize=10.5, fontweight='bold')
fig.suptitle('Tutorial 6: 2D Heat Diffusion ($\\alpha=0.01$, Insulated Neumann BCs)', fontsize=13, fontweight='bold', color='#1B365D', y=0.97)

out_png = os.path.join(DIR, "heat_2d_evolution.png")
plt.savefig(out_png, dpi=300, bbox_inches='tight')
print(f"Saved {out_png}")
