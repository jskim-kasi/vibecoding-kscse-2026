#!/usr/bin/env python3
"""Tutorial 4: Kepler Two-Body Orbit — Forward Euler vs. RK4."""
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

DIR = os.path.dirname(os.path.abspath(__file__))

mu = 1.0
e = 0.6
T_orb = 2.0 * np.pi  # a = 1 => T = 2*pi
dt = 0.005
n_orbits = 5
n_steps = int(n_orbits * T_orb / dt)

r0 = np.array([1.0 - e, 0.0])
v0 = np.array([0.0, np.sqrt((1.0 + e) / (1.0 - e))])

def accel(r):
    r2 = np.dot(r, r)
    return -mu * r / (r2 * np.sqrt(r2))

def energy(r, v):
    return 0.5 * np.dot(v, v) - mu / np.linalg.norm(r)

def ang_mom(r, v):
    return r[0] * v[1] - r[1] * v[0]

def integrate(method):
    r = r0.copy()
    v = v0.copy()
    rs = np.zeros((n_steps + 1, 2))
    Es = np.zeros(n_steps + 1)
    Ls = np.zeros(n_steps + 1)
    rs[0], Es[0], Ls[0] = r, energy(r, v), ang_mom(r, v)

    for k in range(n_steps):
        if method == "euler":
            a = accel(r)
            r = r + dt * v
            v = v + dt * a
        elif method == "rk4":
            k1_r, k1_v = v, accel(r)
            k2_r, k2_v = v + 0.5 * dt * k1_v, accel(r + 0.5 * dt * k1_r)
            k3_r, k3_v = v + 0.5 * dt * k2_v, accel(r + 0.5 * dt * k2_r)
            k4_r, k4_v = v + dt * k3_v, accel(r + dt * k3_r)
            r = r + (dt / 6.0) * (k1_r + 2 * k2_r + 2 * k3_r + k4_r)
            v = v + (dt / 6.0) * (k1_v + 2 * k2_v + 2 * k3_v + k4_v)
        rs[k + 1] = r
        Es[k + 1] = energy(r, v)
        Ls[k + 1] = ang_mom(r, v)
    return rs, Es, Ls

E0 = energy(r0, v0)
L0 = ang_mom(r0, v0)
orbits = np.arange(n_steps + 1) * dt / T_orb

res = {}
for m in ["euler", "rk4"]:
    rs, Es, Ls = integrate(m)
    dE = np.abs((Es - E0) / E0)
    dL = np.abs((Ls - L0) / L0)
    res[m] = (rs, dE, dL)
    print(f"{m:7s}: max|dE/E0|={dE.max():.3e}, final|dE/E0|={dE[-1]:.3e}, max|dL/L0|={dL.max():.3e}")

# Exact ellipse for reference
theta = np.linspace(0, 2 * np.pi, 400)
r_exact = (1 - e**2) / (1 + e * np.cos(theta))
x_ex, y_ex = r_exact * np.cos(theta), r_exact * np.sin(theta)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.6), dpi=300)
fig.patch.set_facecolor('#ffffff')

# Left: Orbit trajectories
ax1.plot(x_ex, y_ex, color='#94A3B8', lw=2.2, ls=':', label='Exact Ellipse ($e=0.6$)')
ax1.plot(res["euler"][0][:, 0], res["euler"][0][:, 1], color='#DC2626', lw=1.1, ls='--', label='Forward Euler (spirals out)')
ax1.plot(res["rk4"][0][:, 0], res["rk4"][0][:, 1], color='#2563EB', lw=1.6, label='RK4 (4th-order)')
ax1.scatter([0], [0], color='#D97706', s=90, zorder=6, label='Central Mass ($\\mu=1$)')
ax1.set_aspect('equal')
ax1.set_xlim(-2.2, 1.3)
ax1.set_ylim(-1.6, 1.6)
ax1.set_xlabel('$x$', fontsize=11, fontweight='bold', color='#1E293B')
ax1.set_ylabel('$y$', fontsize=11, fontweight='bold', color='#1E293B')
ax1.set_title('2D Kepler Orbits (5 Periods, $\\Delta t=0.005$)', fontsize=11.5, fontweight='bold', color='#1B365D')
ax1.grid(True, linestyle='--', alpha=0.35, color='#CBD5E1')
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
ax1.legend(loc='lower left', fontsize=8.2, frameon=True, facecolor='#F8FAFC')

# Right: Relative Energy Error
ax2.semilogy(orbits[1:], np.maximum(res["euler"][1][1:], 1e-16), color='#DC2626', lw=1.6, label='Forward Euler (unbounded drift)')
ax2.semilogy(orbits[1:], np.maximum(res["rk4"][1][1:], 1e-16), color='#2563EB', lw=1.6, label='RK4 (4th-order accuracy)')
ax2.set_xlim(0, n_orbits)
ax2.set_ylim(1e-10, 2)
ax2.set_xlabel('Orbit Number ($t / T$)', fontsize=11, fontweight='bold', color='#1E293B')
ax2.set_ylabel('Relative Energy Error $|\\Delta E / E_0|$', fontsize=11, fontweight='bold', color='#1E293B')
ax2.set_title('Energy Conservation Verification', fontsize=11.5, fontweight='bold', color='#1B365D')
ax2.grid(True, which='both', linestyle='--', alpha=0.35, color='#CBD5E1')
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
ax2.legend(loc='center right', fontsize=8.5, frameon=True, facecolor='#F8FAFC')

plt.tight_layout()
out_png = os.path.join(DIR, "kepler_orbit.png")
plt.savefig(out_png, dpi=300)
print(f"Saved {out_png}")
