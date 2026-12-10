#!/usr/bin/env python3
"""Generate crisp HLL Riemann wave-fan + Euler equations figure for T7."""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

DIR = os.path.dirname(os.path.abspath(__file__))
NAVY = '#1B365D'
DARK = '#1E293B'
BLUE = '#2563EB'
RED = '#DC2626'
GREEN = '#059669'

fig, ax = plt.subplots(figsize=(6.4, 4.6), dpi=300)
fig.patch.set_facecolor('#ffffff')
ax.set_xlim(-3.2, 3.2)
ax.set_ylim(-0.3, 3.3)
ax.axis('off')

# t-axis and x-axis
ax.annotate("", xy=(3.0, 0), xytext=(-3.0, 0), arrowprops=dict(arrowstyle="-|>", color=DARK, lw=1.4))
ax.annotate("", xy=(0, 2.9), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color='#94A3B8', lw=1.1, ls='--'))
ax.text(3.05, 0, "$x$", fontsize=11, fontweight='bold', va='center', color=DARK)
ax.text(0, 3.02, "$t$", fontsize=11, fontweight='bold', ha='center', color='#64748B')
ax.text(0, -0.22, "$x_{i+1/2}$", fontsize=10.5, ha='center', fontweight='bold', color=NAVY)

# HLL characteristics S_L and S_R
ax.plot([0, -2.2], [0, 2.5], color=BLUE, lw=2.4)
ax.plot([0, 2.3], [0, 2.5], color=RED, lw=2.4)
ax.plot([0, 0.35], [0, 2.5], color=GREEN, lw=1.5, ls=':')

ax.text(-2.25, 2.65, "$S_L$ (min wave speed)", fontsize=9.5, fontweight='bold', color=BLUE, ha='center')
ax.text(2.35, 2.65, "$S_R$ (max wave speed)", fontsize=9.5, fontweight='bold', color=RED, ha='center')
ax.text(0.42, 2.60, "Contact", fontsize=8.5, color=GREEN, ha='center')

# Regions
ax.text(-2.1, 1.0, "$\\mathbf{U}_L$", fontsize=13, fontweight='bold', color=NAVY, ha='center')
ax.text(2.1, 1.0, "$\\mathbf{U}_R$", fontsize=13, fontweight='bold', color=NAVY, ha='center')
star_box = patches.FancyBboxPatch((-0.75, 1.25), 1.5, 0.85,
                                  boxstyle="round,pad=0.06,rounding_size=0.12",
                                  facecolor='#EFF6FF', edgecolor=NAVY, lw=1.3)
ax.add_patch(star_box)
ax.text(0.0, 1.67, "$\\mathbf{U}^*$ (HLL)\nSingle Avg State", fontsize=9.5, fontweight='bold', color=NAVY, ha='center', va='center')

ax.set_title("HLL Approximate Riemann Fan at Cell Interface $x_{i+1/2}$", fontsize=11.5, fontweight='bold', color=NAVY, pad=6)
plt.tight_layout()
out = os.path.join(DIR, "fig_hll_riemann.png")
plt.savefig(out, dpi=300)
print(f"Saved {out}")
