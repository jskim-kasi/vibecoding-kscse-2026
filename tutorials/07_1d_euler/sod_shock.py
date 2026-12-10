#!/usr/bin/env python3
"""Tutorial 7: 1D Compressible Euler Equations — Sod Shock Tube (HLL vs Exact Riemann)."""
import os
import numpy as np
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

DIR = os.path.dirname(os.path.abspath(__file__))

gamma = 1.4
N = 400
dx = 1.0 / N
x = (np.arange(N) + 0.5) * dx
t_end = 0.20
cfl = 0.4

# Primitive -> Conservative
def prim_to_cons(rho, u, p):
    E = p / (gamma - 1.0) + 0.5 * rho * u**2
    return np.vstack([rho, rho * u, E])

def cons_to_prim(U):
    rho = U[0]
    u = U[1] / rho
    p = (gamma - 1.0) * (U[2] - 0.5 * rho * u**2)
    return rho, u, p

def flux(U):
    rho, u, p = cons_to_prim(U)
    return np.vstack([rho * u, rho * u**2 + p, (U[2] + p) * u])

# Initial condition (Sod)
rho0 = np.where(x < 0.5, 1.0, 0.125)
u0 = np.zeros(N)
p0 = np.where(x < 0.5, 1.0, 0.1)
U = prim_to_cons(rho0, u0, p0)

t = 0.0
steps = 0
while t < t_end:
    rho, u, p = cons_to_prim(U)
    c = np.sqrt(gamma * p / rho)
    smax = float(np.max(np.abs(u) + c))
    dt = min(cfl * dx / smax, t_end - t)

    # Zero-gradient ghost cells
    Ug = np.pad(U, ((0, 0), (1, 1)), mode='edge')
    UL = Ug[:, :-1]
    UR = Ug[:, 1:]

    rhoL, uL, pL = cons_to_prim(UL)
    rhoR, uR, pR = cons_to_prim(UR)
    cL = np.sqrt(gamma * pL / rhoL)
    cR = np.sqrt(gamma * pR / rhoR)

    SL = np.minimum(uL - cL, uR - cR)
    SR = np.maximum(uL + cL, uR + cR)
    FL = flux(UL)
    FR = flux(UR)

    # HLL Riemann flux
    F_hll = np.where(
        SL >= 0.0, FL,
        np.where(SR <= 0.0, FR, (SR * FL - SL * FR + SL * SR * (UR - UL)) / (SR - SL + 1e-30))
    )
    U = U - (dt / dx) * (F_hll[:, 1:] - F_hll[:, :-1])
    t += dt
    steps += 1

rho_num, u_num, p_num = cons_to_prim(U)
e_num = p_num / ((gamma - 1.0) * rho_num)

# Exact Riemann solver for Sod problem
def exact_sod(x_arr, t_val):
    rhoL, uL, pL = 1.0, 0.0, 1.0
    rhoR, uR, pR = 0.125, 0.0, 0.1
    cL = np.sqrt(gamma * pL / rhoL)
    cR = np.sqrt(gamma * pR / rhoR)

    def f_side(p, rho_k, p_k, c_k):
        if p > p_k:
            A = 2.0 / ((gamma + 1.0) * rho_k)
            B = (gamma - 1.0) / (gamma + 1.0) * p_k
            return (p - p_k) * np.sqrt(A / (p + B))
        else:
            return (2.0 * c_k / (gamma - 1.0)) * ((p / p_k)**((gamma - 1.0) / (2.0 * gamma)) - 1.0)

    p_star = brentq(lambda p: f_side(p, rhoL, pL, cL) + f_side(p, rhoR, pR, cR) + (uR - uL), 1e-6, 5.0)
    u_star = 0.5 * (uL + uR) + 0.5 * (f_side(p_star, rhoR, pR, cR) - f_side(p_star, rhoL, pL, cL))

    rho_ex = np.zeros_like(x_arr)
    u_ex = np.zeros_like(x_arr)
    p_ex = np.zeros_like(x_arr)
    S = (x_arr - 0.5) / t_val

    for i, s in enumerate(S):
        if s <= u_star:
            # Left of contact (rarefaction)
            if s <= uL - cL:
                rho_ex[i], u_ex[i], p_ex[i] = rhoL, uL, pL
            else:
                c_starL = cL * (p_star / pL)**((gamma - 1.0) / (2.0 * gamma))
                if s <= u_star - c_starL:
                    u_ex[i] = (2.0 / (gamma + 1.0)) * (cL + 0.5 * (gamma - 1.0) * uL + s)
                    c_fan = (2.0 / (gamma + 1.0)) * (cL + 0.5 * (gamma - 1.0) * (uL - s))
                    rho_ex[i] = rhoL * (c_fan / cL)**(2.0 / (gamma - 1.0))
                    p_ex[i] = pL * (c_fan / cL)**(2.0 * gamma / (gamma - 1.0))
                else:
                    rho_ex[i] = rhoL * (p_star / pL)**(1.0 / gamma)
                    u_ex[i] = u_star
                    p_ex[i] = p_star
        else:
            # Right of contact (shock)
            S_shock = uR + cR * np.sqrt((gamma + 1.0) / (2.0 * gamma) * (p_star / pR) + (gamma - 1.0) / (2.0 * gamma))
            if s >= S_shock:
                rho_ex[i], u_ex[i], p_ex[i] = rhoR, uR, pR
            else:
                num = (p_star / pR) + (gamma - 1.0) / (gamma + 1.0)
                den = (gamma - 1.0) / (gamma + 1.0) * (p_star / pR) + 1.0
                rho_ex[i] = rhoR * (num / den)
                u_ex[i] = u_star
                p_ex[i] = p_star

    e_ex = p_ex / ((gamma - 1.0) * rho_ex)
    return rho_ex, u_ex, p_ex, e_ex

rho_ex, u_ex, p_ex, e_ex = exact_sod(x, t_end)
l1_rho = float(np.mean(np.abs(rho_num - rho_ex)))
print(f"Steps={steps}, t={t:.4f}, L1_error(rho)={l1_rho:.4e}")

fig, axes = plt.subplots(2, 2, figsize=(9.8, 6.2), dpi=300, sharex=True)
fig.patch.set_facecolor('#ffffff')

panels = [
    (axes[0, 0], rho_num, rho_ex, 'Density $\\rho$'),
    (axes[0, 1], u_num,   u_ex,   'Velocity $u$'),
    (axes[1, 0], p_num,   p_ex,   'Pressure $P$'),
    (axes[1, 1], e_num,   e_ex,   'Internal Energy $e$'),
]

for ax, y_num, y_ex, ylabel in panels:
    ax.plot(x, y_ex, color='#DC2626', lw=2.0, label='Exact Riemann')
    ax.plot(x, y_num, color='#1B365D', lw=1.6, ls='--', label='HLL FVM (N=400)')
    ax.set_ylabel(ylabel, fontsize=10.5, fontweight='bold', color='#1E293B')
    ax.grid(True, linestyle='--', alpha=0.35, color='#CBD5E1')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.legend(loc='best', fontsize=8.5, frameon=True, facecolor='#F8FAFC')

axes[1, 0].set_xlabel('$x$', fontsize=10.5, fontweight='bold')
axes[1, 1].set_xlabel('$x$', fontsize=10.5, fontweight='bold')
fig.suptitle(f'Tutorial 7: 1D Euler Equations — Sod Shock Tube ($t = {t_end:.2f}$, $L_1(\\rho)={l1_rho:.3e}$)',
             fontsize=12.5, fontweight='bold', color='#1B365D', y=0.98)

plt.tight_layout(rect=[0, 0, 1, 0.95])
out_png = os.path.join(DIR, "sod_shock_tube.png")
plt.savefig(out_png, dpi=300)
print(f"Saved {out_png}")
