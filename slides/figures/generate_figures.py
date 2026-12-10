#!/usr/bin/env python3
"""Generate clean, high-DPI 300-DPI figures for Slides 2, 3, 4, 5, 6, 7, 9, 23."""
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

DIR = os.path.dirname(os.path.abspath(__file__))
NAVY = '#1B365D'
DARK = '#1E293B'
MUTED = '#64748B'
BLUE = '#2563EB'
GREEN = '#059669'
AMBER = '#D97706'
RED = '#DC2626'

# -------------------------------------------------------------------------
# 1. Slide 2: Vibe Coding Loop -> Agentic Engineering (Clean Cycle Diagram)
# -------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.5, 5.2), dpi=300)
fig.patch.set_facecolor('#ffffff')
ax.set_xlim(0, 10)
ax.set_ylim(0, 7)
ax.axis('off')

steps = [
    (5.0, 5.7, "1. Physical / Math Intent", "Natural language spec + equations", NAVY),
    (8.2, 3.6, "2. AI Code Generation", "LLM writes code + tests", BLUE),
    (6.8, 1.3, "3. Compile & Execute", "Run locally or on HPC", GREEN),
    (3.2, 1.3, "4. Numerical Verification", "Exact limits, conservation, residuals", AMBER),
    (1.8, 3.6, "5. Refine & Document", "Feed errors back, write Markdown", "#7C3AED"),
]

for cx, cy, title, sub, col in steps:
    box = patches.FancyBboxPatch((cx - 1.55, cy - 0.62), 3.1, 1.24,
                                 boxstyle="round,pad=0.08,rounding_size=0.18",
                                 facecolor='#F8FAFC', edgecolor=col, linewidth=2.0)
    ax.add_patch(box)
    ax.text(cx, cy + 0.18, title, ha='center', va='center', fontsize=10, fontweight='bold', color=col)
    ax.text(cx, cy - 0.22, sub, ha='center', va='center', fontsize=8.2, color=DARK)

# Arrows around the pentagon
arrows = [
    ((6.35, 5.25), (7.6, 4.25)),
    ((8.0, 2.9), (7.3, 1.98)),
    ((5.2, 1.3), (4.8, 1.3)),
    ((2.7, 1.98), (2.0, 2.9)),
    ((2.4, 4.25), (3.65, 5.25)),
]
for (x1, y1), (x2, y2) in arrows:
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.8, mutation_scale=15))

ax.text(5.0, 3.55, "Agentic\nEngineering\nLoop (2026)", ha='center', va='center',
        fontsize=11, fontweight='bold', color=NAVY)
plt.tight_layout()
plt.savefig(os.path.join(DIR, "fig_vibe_loop.png"), dpi=300)
plt.close(fig)

# -------------------------------------------------------------------------
# 2. Slide 4: Artificial Analysis Intelligence Index v5.0.2 (Dec 2026)
# -------------------------------------------------------------------------
models = [
    "Claude Fable 5.2 (Max)",
    "GPT-6.2 Astra (Max)",
    "Gemini 4 Neon (xhigh)",
    "Gemini 4 Carbon (high)",
    "Claude Opus 5.5 (Max)",
    "GPT-6.2 Sol (Max)",
    "Claude Sonnet 5.5 (Max)",
    "Gemini 4 Hydrogen (xhigh)",
    "Nemotron 3 Ultra (Open)",
    "Kimi K3.1 Pro (Open)",
    "GLM-5.4 (High/Max)",
]
intel_scores = [64.8, 62.2, 61.6, 60.1, 59.1, 57.0, 55.0, 54.0, 48.2, 46.6, 42.0]
colors = [NAVY, "#0D9488", BLUE, BLUE, NAVY, "#0D9488", NAVY, BLUE, "#65A30D", GREEN, AMBER]

fig, ax = plt.subplots(figsize=(7.8, 5.4), dpi=300)
fig.patch.set_facecolor('#ffffff')
y_pos = np.arange(len(models))
bars = ax.barh(y_pos, intel_scores, color=colors, height=0.62)
ax.set_yticks(y_pos)
ax.set_yticklabels(models, fontsize=9.5, fontweight='bold', color=DARK)
ax.invert_yaxis()
ax.set_xlim(0, 75)
ax.set_xlabel("Artificial Analysis Intelligence Index v5.0.2 (0–100)", fontsize=10.5, fontweight='bold', color=DARK)
ax.set_title("Intelligence Index Leaderboard (December 2026)", fontsize=12, fontweight='bold', color=NAVY, pad=10)
ax.grid(axis='x', linestyle='--', alpha=0.35, color='#CBD5E1')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

for bar, sc in zip(bars, intel_scores):
    ax.text(sc + 0.8, bar.get_y() + bar.get_height()/2, f"{sc:.1f}",
            va='center', fontsize=9.2, fontweight='bold', color=DARK)

ax.text(0.99, -0.14, "Source: ArtificialAnalysis.ai (Intelligence Index v5.0.2, Dec 2026).",
        transform=ax.transAxes, ha='right', fontsize=7.5, color=MUTED)
plt.tight_layout()
plt.savefig(os.path.join(DIR, "fig_ai_intelligence_index.png"), dpi=300)
plt.close(fig)

# -------------------------------------------------------------------------
# 3. Slide 5: Intelligence vs. API Output Cost & Reasoning Tax (Pareto Plot)
# -------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10.2, 4.8), dpi=300)
fig.patch.set_facecolor('#ffffff')

pts = [
    ("Claude Fable 5.2 (Max)", 40.0, 64.8, NAVY, "o", (11.5, 65.8)),
    ("GPT-6.2 Astra (Max)", 40.0, 62.2, "#0D9488", "s", (24.0, 56.2)),
    ("Gemini 4 Neon (xhigh)", 15.0, 61.6, BLUE, "^", (4.0, 63.4)),
    ("Gemini 4 Carbon (high)", 20.0, 60.1, BLUE, "P", (5.2, 60.5)),
    ("Claude Opus 5.5 (Max)", 20.0, 59.1, "#4F46E5", "D", (18.5, 52.8)),
    ("GPT-6.2 Sol (Max)", 10.0, 57.0, "#0D9488", "v", (3.6, 56.8)),
    ("Claude Sonnet 5.5 (Max)", 10.0, 55.0, NAVY, "h", (3.8, 52.5)),
    ("Gemini 4 Hydrogen", 1.5, 56.5, BLUE, "*", (0.95, 59.8)),
]

for name, price, score, col, mk, (tx, ty) in pts:
    ax.scatter([price], [score], color=col, marker=mk, s=145 if mk != "*" else 210, zorder=5, edgecolors='white', lw=1.0)
    ax.annotate(f"{name}\n(${price:.1f}/1M out)" if price < 2 else f"{name}\n(${price:.0f}/1M out)",
                xy=(price, score), xytext=(tx, ty),
                fontsize=8.3, fontweight='bold', color=col,
                arrowprops=dict(arrowstyle='->', color=col, lw=1.0))

# Pareto frontier line
pareto_x = [1.5, 15.0, 40.0]
pareto_y = [56.5, 61.6, 64.8]
ax.plot(pareto_x, pareto_y, color=MUTED, ls='--', lw=1.5, alpha=0.8,
        label='Pareto Frontier (Best Intelligence for the Price)')

ax.set_xscale('log')
ax.set_xlim(0.7, 85)
ax.set_ylim(50, 68.5)
ax.set_xlabel("Output API Price (USD per 1M Output Tokens, log scale)", fontsize=10.5, fontweight='bold', color=DARK)
ax.set_ylabel("Intelligence Index (v5.0)", fontsize=10.5, fontweight='bold', color=DARK)
ax.set_title("Intelligence vs. Token Cost — Why Model Routing & Fast Tiers Matter", fontsize=12, fontweight='bold', color=NAVY, pad=10)
ax.grid(True, which='both', linestyle='--', alpha=0.35, color='#CBD5E1')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.legend(loc='lower right', fontsize=9, frameon=True, facecolor='#F8FAFC')
ax.text(0.99, -0.15, "Source: ArtificialAnalysis.ai (Dec 2026). Note: Max-effort reasoning bills both internal thinking tokens and visible output.",
        transform=ax.transAxes, ha='right', fontsize=7.5, color=MUTED)
plt.tight_layout()
plt.savefig(os.path.join(DIR, "fig_speed_cost_pareto.png"), dpi=300)
plt.close(fig)

# -------------------------------------------------------------------------
# 4. Slide 5: Local & Open-Weight AI Hardware Sizing (VRAM vs Active Params)
# -------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.6, 4.9), dpi=300)
fig.patch.set_facecolor('#ffffff')

local_models = [
    ("Nemotron-3.5 Nano/Lightning\n(30B total / 3B active)", 18, 120, GREEN, (10.5, 102)),
    ("Qwen / Llama 27B–32B\n(Dense FP4/INT4)", 20, 75, BLUE, (24, 78)),
    ("Nemotron-3.5 Super\n(120B total / 12B active)", 70, 55, NAVY, (50, 70)),
    ("DeepSeek MoE (Quantized)\n(Multi-GPU Server)", 160, 42, AMBER, (115, 56)),
    ("Nemotron-3 Ultra\n(550B total / 55B active)", 300, 32, RED, (165, 22)),
]

for lbl, vram, tps, col, (tx, ty) in local_models:
    ax.scatter([vram], [tps], s=220, color=col, alpha=0.88, edgecolors='white', lw=1.2, zorder=5)
    ax.annotate(lbl, xy=(vram, tps), xytext=(tx, ty),
                fontsize=8.3, fontweight='bold', color=col,
                arrowprops=dict(arrowstyle='->', color=col, lw=0.9))

ax.axvspan(8, 26, color='#DCFCE7', alpha=0.45, label='Single Workstation GPU (24 GB RTX 3090/4090)')
ax.axvspan(26, 96, color='#DBEAFE', alpha=0.35, label='Dual-GPU / 80–96 GB Node (A100/H100)')
ax.axvspan(96, 450, color='#FEF3C7', alpha=0.35, label='Multi-GPU HPC Cluster (4x–8x H100/B200)')

ax.set_xscale('log')
ax.set_xlim(8, 450)
ax.set_ylim(15, 145)
ax.set_xlabel("Approximate VRAM Footprint (GB, quantized weights, log scale)", fontsize=10, fontweight='bold', color=DARK)
ax.set_ylabel("Typical Local Throughput (tokens / s)", fontsize=10, fontweight='bold', color=DARK)
ax.set_title("Local Open-Weight Coding Models: Hardware Footprint vs. Speed", fontsize=11.5, fontweight='bold', color=NAVY, pad=10)
ax.grid(True, which='both', linestyle='--', alpha=0.35, color='#CBD5E1')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.legend(loc='upper right', fontsize=8.0, frameon=True, facecolor='#ffffff')
plt.tight_layout()
plt.savefig(os.path.join(DIR, "fig_local_ai_vram.png"), dpi=300)
plt.close(fig)

# -------------------------------------------------------------------------
# 5. Slide 6: CLI Agent Workflow on HPC (SSH -> Node -> CLI -> Plot)
# -------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.6, 4.8), dpi=300)
fig.patch.set_facecolor('#ffffff')
ax.set_xlim(0, 10)
ax.set_ylim(0, 6.5)
ax.axis('off')

nodes = [
    (1.4, 4.8, 2.2, 1.3, "Laptop / Terminal", "ssh hpc-cluster\n(KISTI / KASI GPU)", MUTED),
    (5.0, 4.8, 2.6, 1.3, "CLI Agent (TUI)", "agy  /  opencode\nClaude Code / Codex", NAVY),
    (8.6, 4.8, 2.2, 1.3, "LLM Backend", "Cloud API or\nLocal vLLM/Ollama", BLUE),
    (2.6, 1.8, 2.8, 1.4, "Build & Run on HPC", "gcc -O3 / nvcc / sbatch\nZero GUI overhead", GREEN),
    (7.4, 1.8, 2.8, 1.4, "Verify & Visualize", "Check conservation laws\nSave 300 DPI PNG", AMBER),
]
for cx, cy, w, h, t, s, col in nodes:
    b = patches.FancyBboxPatch((cx - w/2, cy - h/2), w, h,
                               boxstyle="round,pad=0.06,rounding_size=0.15",
                               facecolor='#F8FAFC', edgecolor=col, lw=2.0)
    ax.add_patch(b)
    ax.text(cx, cy + 0.22, t, ha='center', va='center', fontsize=9.5, fontweight='bold', color=col)
    ax.text(cx, cy - 0.24, s, ha='center', va='center', fontsize=8.0, color=DARK)

for (x1, y1), (x2, y2) in [
    ((2.55, 4.8), (3.65, 4.8)),
    ((6.35, 4.8), (7.45, 4.8)),
    ((4.5, 4.1), (3.1, 2.55)),
    ((4.05, 1.8), (5.95, 1.8)),
    ((6.9, 2.55), (5.5, 4.1)),
]:
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.6, mutation_scale=14))

ax.text(5.0, 0.45, "Why CLI Agents? They run natively inside SSH sessions where your data & GPUs live.",
        ha='center', fontsize=9.2, fontweight='bold', color=NAVY)
plt.tight_layout()
plt.savefig(os.path.join(DIR, "fig_cli_hpc_workflow.png"), dpi=300)
plt.close(fig)

# -------------------------------------------------------------------------
# 6. Slide 8: Tools Landscape (Neutral 3-Tier Map by Interface Type)
# -------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.6, 4.8), dpi=300)
fig.patch.set_facecolor('#ffffff')
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')

ax.text(5.0, 9.55, "2026 Vibe Coding Tools by Interface Tier",
        ha='center', va='center', fontsize=11.5, fontweight='bold', color=NAVY)

tiers = [
    (6.5, "#EFF6FF", "#93C5FD", NAVY,
     "VISUAL IDEs  —  Code Editing, Plotting & Remote-SSH",
     [
         ("VS Code", "Claude Code / Codex / Antigravity"),
         ("Cursor", "AI-native VS Code fork"),
         ("Windsurf", "Proactive Flows fork"),
     ]),
    (3.6, "#F8FAFC", "#CBD5E1", DARK,
     "VENDOR DESKTOP APPS  —  Multi-Agent Command Centers",
     [
         ("Google Antigravity 2.0", "Desktop + Connect over SSH"),
         ("Claude Desktop", "Code Tab + SSH / Worktrees"),
         ("ChatGPT Desktop", "Work + Codex Cloud"),
     ]),
    (0.7, "#ECFDF5", "#6EE7B7", GREEN,
     "TERMINAL CLIs  —  Zero-GUI Agents Inside HPC / GPU SSH",
     [
         ("Claude Code", "claude"),
         ("Codex CLI", "codex"),
         ("Antigravity CLI", "agy"),
         ("OpenCode (OSS)", "opencode"),
     ]),
]

for y0, bg, border, hdr_col, hdr_txt, cards in tiers:
    band = patches.FancyBboxPatch(
        (0.2, y0), 9.6, 2.4,
        boxstyle="round,pad=0.05,rounding_size=0.18",
        facecolor=bg, edgecolor=border, linewidth=1.3
    )
    ax.add_patch(band)
    ax.text(0.45, y0 + 2.04, hdr_txt, ha='left', va='center',
            fontsize=8.6, fontweight='bold', color=hdr_col)

    n = len(cards)
    gap = 0.18
    total_w = 9.2
    card_w = (total_w - gap * (n - 1)) / n
    for i, (title, sub) in enumerate(cards):
        cx = 0.40 + i * (card_w + gap)
        card = patches.FancyBboxPatch(
            (cx, y0 + 0.22), card_w, 1.42,
            boxstyle="round,pad=0.03,rounding_size=0.12",
            facecolor='#FFFFFF', edgecolor=border, linewidth=1.1
        )
        ax.add_patch(card)
        ax.text(cx + card_w / 2, y0 + 1.12, title,
                ha='center', va='center', fontsize=8.8, fontweight='bold', color=NAVY)
        ax.text(cx + card_w / 2, y0 + 0.60, sub,
                ha='center', va='center', fontsize=7.6, color=MUTED)

ax.text(5.0, 0.22,
        "Equal standing within each tier — choose by workflow (SSH terminal, multi-agent app, or visual IDE).",
        ha='center', va='center', fontsize=8.0, style='italic', color=MUTED)

plt.tight_layout()
plt.savefig(os.path.join(DIR, "fig_tools_quadrant.png"), dpi=300)
plt.close(fig)

# -------------------------------------------------------------------------
# 7. Slide 9: Tutorial Complexity Ladder
# -------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.6, 4.9), dpi=300)
fig.patch.set_facecolor('#ffffff')

tuts = [
    "T1: Multi-Lang Hello World (CLI)",
    "T2: GEMM & Roofline Analysis",
    "T3: CW + Noise -> FFT (DSP)",
    "T4: Kepler Orbit ODE (Euler vs RK4)",
    "T5: 2D Poisson (Jacobi vs SOR)",
    "T6: 2D Heat Diffusion (FTCS + CFL)",
    "T7: 1D Euler Sod Shock Tube",
]
mins = [10, 15, 15, 15, 15, 15, 20]
cols = [MUTED, BLUE, "#0D9488", GREEN, AMBER, "#EA580C", NAVY]

y = np.arange(len(tuts))
bars = ax.barh(y, mins, color=cols, height=0.58)
ax.set_yticks(y)
ax.set_yticklabels(tuts, fontsize=9.5, fontweight='bold', color=DARK)
ax.invert_yaxis()
ax.set_xlim(0, 26)
ax.set_xlabel("Suggested Live Demo Time (minutes, Total = 105 min)", fontsize=9.8, fontweight='bold', color=DARK)
ax.set_title("Tutorial Roadmap: CLI Basics to Gas Dynamics", fontsize=11.2, fontweight='bold', color=NAVY, pad=10)
ax.grid(axis='x', linestyle='--', alpha=0.35, color='#CBD5E1')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
for b, m in zip(bars, mins):
    ax.text(m + 0.5, b.get_y() + b.get_height()/2, f"{m} min", va='center', fontsize=9, fontweight='bold', color=DARK)
plt.tight_layout()
plt.savefig(os.path.join(DIR, "fig_tutorial_roadmap.png"), dpi=300, bbox_inches='tight', pad_inches=0.08)
plt.close(fig)

# -------------------------------------------------------------------------
# 8. Slide 23: Markdown Raw vs Rendered Preview
# -------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.6, 4.8), dpi=300)
fig.patch.set_facecolor('#ffffff')
ax.set_xlim(0, 10)
ax.set_ylim(0, 6.5)
ax.axis('off')

# Left: Raw Markdown
b1 = patches.FancyBboxPatch((0.2, 0.5), 4.5, 5.5, boxstyle="round,pad=0.05,rounding_size=0.12",
                            facecolor='#F4F6F9', edgecolor='#CBD5E1', lw=1.2)
ax.add_patch(b1)
ax.text(2.45, 5.7, "Raw Markdown (REPORT.md)", ha='center', fontsize=9.5, fontweight='bold', color=NAVY)
raw_lines = [
    "# 1D Euler Verification",
    "",
    "Solve $\\partial_t U + \\partial_x F(U) = 0$.",
    "",
    "| Scheme | N | L1(rho) |",
    "| :--- | :---: | :---: |",
    "| HLL FVM | 400 | 7.81e-3 |",
    "",
    "```bash",
    "python3 sod_shock.py",
    "```",
    "",
    "![Sod](sod_shock_tube.png)"
]
for i, ln in enumerate(raw_lines):
    ax.text(0.4, 5.15 - i * 0.35, ln, fontsize=7.6, family='monospace', color=DARK)

# Arrow
ax.annotate("", xy=(5.25, 3.25), xytext=(4.8, 3.25),
            arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=2.0, mutation_scale=16))

# Right: Rendered View
b2 = patches.FancyBboxPatch((5.35, 0.5), 4.45, 5.5, boxstyle="round,pad=0.05,rounding_size=0.12",
                            facecolor='#FFFFFF', edgecolor=NAVY, lw=1.5)
ax.add_patch(b2)
ax.text(7.57, 5.7, "Rendered (GitHub / PDF / IDE)", ha='center', fontsize=9.5, fontweight='bold', color=NAVY)
ax.text(5.6, 5.05, "1D Euler Verification", fontsize=11, fontweight='bold', color=NAVY)
ax.plot([5.6, 9.5], [4.82, 4.82], color='#CBD5E1', lw=0.8)
ax.text(5.6, 4.45, "Solve  ∂U/∂t + ∂F(U)/∂x = 0.", fontsize=8.8, color=DARK)
# Mini table
tbl = patches.Rectangle((5.6, 3.35), 3.9, 0.8, facecolor='#F8FAFC', edgecolor='#CBD5E1', lw=0.8)
ax.add_patch(tbl)
ax.text(5.75, 3.92, "Scheme       N     L1(rho)", fontsize=7.8, fontweight='bold', color=NAVY)
ax.text(5.75, 3.55, "HLL FVM     400    7.81e-3", fontsize=7.8, color=DARK)
# Mini code
cd = patches.Rectangle((5.6, 2.55), 3.9, 0.55, facecolor='#F1F5F9', edgecolor='none')
ax.add_patch(cd)
ax.text(5.75, 2.80, "python3 sod_shock.py", fontsize=7.8, family='monospace', color=BLUE)
# Mini plot box
pl = patches.Rectangle((5.6, 0.8), 3.9, 1.45, facecolor='#EFF6FF', edgecolor=BLUE, lw=0.8)
ax.add_patch(pl)
xs = np.linspace(5.8, 9.3, 40)
ax.plot(xs, 1.8 - 0.7*(1/(1+np.exp(-(xs-7.5)*4))), color=RED, lw=1.6)
ax.text(7.55, 1.0, "[Embedded 300 DPI Figure]", ha='center', fontsize=7.5, color=NAVY)

plt.tight_layout()
plt.savefig(os.path.join(DIR, "fig_markdown_preview.png"), dpi=300)
plt.close(fig)

# -------------------------------------------------------------------------
# 9. Slide 21: 2D Finite-Difference Square Grid & 5-Point Stencil (i, j, k)
# -------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(5.8, 5.6), dpi=300)
fig.patch.set_facecolor('#ffffff')
ax.set_facecolor('#ffffff')
ax.set_aspect('equal')

n_pts = 7
xs = np.arange(n_pts)
ys = np.arange(n_pts)

# Draw grid lines
for x in xs:
    ax.plot([x, x], [0, n_pts - 1], color='#CBD5E1', lw=1.0, zorder=1)
for y in ys:
    ax.plot([0, n_pts - 1], [y, y], color='#CBD5E1', lw=1.0, zorder=1)

# Boundary highlight shading
rect_bc = patches.Rectangle((0, 0), n_pts - 1, n_pts - 1, facecolor='none',
                            edgecolor='#0D9488', lw=2.2, ls='--', zorder=2)
ax.add_patch(rect_bc)

# Plot all nodes
for x in xs:
    for y in ys:
        is_bc = (x == 0 or x == n_pts - 1 or y == 0 or y == n_pts - 1)
        if is_bc:
            ax.scatter([x], [y], s=55, color='#99F6E4', edgecolors='#0D9488', lw=1.2, zorder=3)
        else:
            ax.scatter([x], [y], s=40, color='#E2E8F0', edgecolors='#94A3B8', lw=0.9, zorder=3)

# Center stencil node (i=3, j=3) and 4 neighbors
ci, cj = 3, 3
# Stencil spokes
ax.plot([ci - 1, ci + 1], [cj, cj], color=NAVY, lw=2.4, zorder=4)
ax.plot([ci, ci], [cj - 1, cj + 1], color=NAVY, lw=2.4, zorder=4)

# Neighbors: left/bottom already updated in SOR (k+1); right/top at (k)
neighbors = [
    (ci - 1, cj, r"$(i-1, j)$", BLUE, (-0.10, 0.34)),
    (ci, cj - 1, r"$(i, j-1)$", BLUE, (0.50, -0.18)),
    (ci + 1, cj, r"$(i+1, j)$", AMBER, (0.20, 0.34)),
    (ci, cj + 1, r"$(i, j+1)$", AMBER, (0.00, 0.34)),
]
for nx, ny, lbl, col, (dx, dy) in neighbors:
    ax.scatter([nx], [ny], s=140, color=col, edgecolors='white', lw=1.2, zorder=6)
    ax.text(nx + dx, ny + dy, lbl, fontsize=9.2, fontweight='bold', color=col,
            ha='center', va='center',
            bbox=dict(boxstyle='round,pad=0.15', facecolor='white', edgecolor='none', alpha=0.85))

# Center point (i, j)
ax.scatter([ci], [cj], s=180, color=NAVY, edgecolors='white', lw=1.4, zorder=7)
ax.text(ci + 0.38, cj - 0.34, r"$(i, j)$", fontsize=10.2, fontweight='bold', color=NAVY,
        ha='center', va='center',
        bbox=dict(boxstyle='round,pad=0.15', facecolor='white', edgecolor='none', alpha=0.9))

# Delta x / Delta y spacing brackets
ax.annotate("", xy=(2, 0.42), xytext=(1, 0.42),
            arrowprops=dict(arrowstyle="<->", color=DARK, lw=1.3))
ax.text(1.5, 0.62, r"$\Delta x$", ha='center', fontsize=9.5, fontweight='bold', color=DARK)
ax.annotate("", xy=(0.42, 2), xytext=(0.42, 1),
            arrowprops=dict(arrowstyle="<->", color=DARK, lw=1.3))
ax.text(0.68, 1.5, r"$\Delta y$", va='center', fontsize=9.5, fontweight='bold', color=DARK)

# Axis labels & ticks
ax.set_xticks(xs)
ax.set_xticklabels([r"$0$", r"$1$", r"$i-1$", r"$i$", r"$i+1$", r"$\cdots$", r"$N-1$"],
                   fontsize=9.0, fontweight='bold', color=DARK)
ax.set_yticks(ys)
ax.set_yticklabels([r"$0$", r"$1$", r"$j-1$", r"$j$", r"$j+1$", r"$\vdots$", r"$N-1$"],
                   fontsize=9.0, fontweight='bold', color=DARK)
ax.set_xlabel(r"Column Index $i$   ($x_i = i\,\Delta x$)", fontsize=10.2, fontweight='bold', color=NAVY, labelpad=6)
ax.set_ylabel(r"Row Index $j$   ($y_j = j\,\Delta y$)", fontsize=10.2, fontweight='bold', color=NAVY, labelpad=6)
ax.set_title(r"2D Finite-Difference Grid & 5-Point Stencil  $\phi_{i,j}^{(k)}$",
             fontsize=11.5, fontweight='bold', color=NAVY, pad=10)

# Legend above the square grid (zero overlap with N-1 row nodes)
leg_handles = [
    patches.Patch(facecolor='#99F6E4', edgecolor='#0D9488', label=r"Boundary ($\phi = 0$)"),
    plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=NAVY, markersize=8.5, label=r"Target $(i, j)$ at iter $k+1$"),
    plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=BLUE, markersize=8, label=r"$(k+1)$ in SOR / $(k)$ in Jacobi"),
    plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=AMBER, markersize=8, label=r"Iter $(k)$ value"),
]
ax.legend(handles=leg_handles, loc='upper center', ncol=2, fontsize=7.8, frameon=True,
          facecolor='#F8FAFC', edgecolor='#CBD5E1', bbox_to_anchor=(0.5, 1.01))

ax.set_xlim(-0.45, n_pts - 0.55)
ax.set_ylim(-0.45, n_pts + 0.55)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.tight_layout()
plt.savefig(os.path.join(DIR, "fig_poisson_grid_stencil.png"), dpi=300)
plt.close(fig)

# -------------------------------------------------------------------------
# 10. Slide 24: 2D Heat Equation — FTCS Space-Time Grid & Stencil (i, j, n)
# -------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.2, 5.2), dpi=300)
fig.patch.set_facecolor('#ffffff')
ax.set_facecolor('#ffffff')
ax.axis('off')

def proj(ix, jy, z):
    """Project (i, j, time_level) onto clean 2D isometric-like axes."""
    px = 1.6 + ix * 1.15 + jy * 0.48
    py = 1.1 + z * 3.1 + jy * 0.36
    return px, py

# Draw lower plane (time n) and upper plane (time n+1)
for z_lvl, edge_col, fill_col, lbl_txt in [
    (0.0, '#94A3B8', '#F8FAFC', r"Time Level $n$  ($t_n = n\,\Delta t$)"),
    (1.0, '#64748B', '#EFF6FF', r"Time Level $n+1$  ($t_{n+1} = (n+1)\,\Delta t$)"),
]:
    c0 = proj(0, 0, z_lvl)
    c1 = proj(4, 0, z_lvl)
    c2 = proj(4, 4, z_lvl)
    c3 = proj(0, 4, z_lvl)
    poly = patches.Polygon([c0, c1, c2, c3], closed=True, facecolor=fill_col, edgecolor=edge_col, lw=1.4, alpha=0.85, zorder=1)
    ax.add_patch(poly)
    for k in range(5):
        p_a, p_b = proj(k, 0, z_lvl), proj(k, 4, z_lvl)
        ax.plot([p_a[0], p_b[0]], [p_a[1], p_b[1]], color='#CBD5E1', lw=0.8, zorder=2)
        q_a, q_b = proj(0, k, z_lvl), proj(4, k, z_lvl)
        ax.plot([q_a[0], q_b[0]], [q_a[1], q_b[1]], color='#CBD5E1', lw=0.8, zorder=2)
    tx, ty = proj(4.15, 3.2 if z_lvl == 0 else 2.0, z_lvl)
    ax.text(tx + 0.15, ty, lbl_txt, fontsize=9.2, fontweight='bold', color=NAVY if z_lvl > 0 else DARK, va='center')

# Highlight 5 stencil points at z = 0 (time n)
ci, cj = 2, 2
p_c0 = proj(ci, cj, 0.0)
p_c1 = proj(ci, cj, 1.0)
stencil_n = [
    (ci - 1, cj, r"$T_{i-1,j}^n$", (-0.65, -0.05)),
    (ci + 1, cj, r"$T_{i+1,j}^n$", (0.68, -0.05)),
    (ci, cj - 1, r"$T_{i,j-1}^n$", (0.55, -0.18)),
    (ci, cj + 1, r"$T_{i,j+1}^n$", (0.58, 0.25)),
    (ci, cj,     r"$T_{i,j}^n$",   (-0.58, -0.34)),
]

# Cross links on plane n
ax.plot([proj(ci - 1, cj, 0)[0], proj(ci + 1, cj, 0)[0]],
        [proj(ci - 1, cj, 0)[1], proj(ci + 1, cj, 0)[1]], color=BLUE, lw=2.0, zorder=3)
ax.plot([proj(ci, cj - 1, 0)[0], proj(ci, cj + 1, 0)[0]],
        [proj(ci, cj - 1, 0)[1], proj(ci, cj + 1, 0)[1]], color=BLUE, lw=2.0, zorder=3)

# Arrows from all 5 nodes at time n up to T_{i,j}^{n+1}
for sx, sy, slbl, (dx, dy) in stencil_n:
    px, py = proj(sx, sy, 0.0)
    is_center = (sx == ci and sy == cj)
    col = NAVY if is_center else BLUE
    ax.annotate("", xy=p_c1, xytext=(px, py),
                arrowprops=dict(arrowstyle="-|>", color=col, lw=1.8 if is_center else 1.2,
                                ls='-' if is_center else '--', shrinkA=6, shrinkB=8, mutation_scale=13),
                zorder=4)
    ax.scatter([px], [py], s=120 if is_center else 95, color=col, edgecolors='white', lw=1.2, zorder=5)
    ax.text(px + dx, py + dy, slbl, fontsize=9.2, fontweight='bold', color=col, ha='center', va='center',
            bbox=dict(boxstyle='round,pad=0.14', facecolor='white', edgecolor='none', alpha=0.88), zorder=6)

# Target node at time n+1
ax.scatter([p_c1[0]], [p_c1[1]], s=180, color=RED, edgecolors='white', lw=1.4, zorder=7)
ax.text(p_c1[0] + 0.0, p_c1[1] + 0.45, r"$T_{i,j}^{n+1}$ (New Value)", fontsize=10.2, fontweight='bold',
        color=RED, ha='center', va='center',
        bbox=dict(boxstyle='round,pad=0.18', facecolor='white', edgecolor=RED, lw=0.9), zorder=8)

# Delta t arrow on left
p_t0 = proj(0, 0, 0.0)
p_t1 = proj(0, 0, 1.0)
ax.annotate("", xy=(p_t1[0] - 0.55, p_t1[1]), xytext=(p_t0[0] - 0.55, p_t0[1]),
            arrowprops=dict(arrowstyle="<->", color=GREEN, lw=1.8))
ax.text(p_t0[0] - 1.15, 0.5 * (p_t0[1] + p_t1[1]), r"$\Delta t$" "\n(Forward)", ha='center', va='center',
        fontsize=9.2, fontweight='bold', color=GREEN)

# Axis arrows for i and j on bottom grid
ax.annotate("", xy=(proj(4.3, -0.35, 0)[0], proj(4.3, -0.35, 0)[1]),
            xytext=(proj(0, -0.35, 0)[0], proj(0, -0.35, 0)[1]),
            arrowprops=dict(arrowstyle="-|>", color=DARK, lw=1.4))
ax.text(proj(2.1, -0.35, 0)[0], proj(2.1, -0.35, 0)[1] - 0.35, r"Index $i$  ($x_i = i\,\Delta x$)",
        ha='center', fontsize=9.5, fontweight='bold', color=DARK)

ax.annotate("", xy=(proj(4.3, 4.1, 0)[0], proj(4.3, 4.1, 0)[1]),
            xytext=(proj(4.3, 0.1, 0)[0], proj(4.3, 0.1, 0)[1]),
            arrowprops=dict(arrowstyle="-|>", color=DARK, lw=1.4))
ax.text(proj(4.65, 1.0, 0)[0] + 0.65, proj(4.65, 1.0, 0)[1] - 0.15, r"Index $j$" "\n" r"($y_j = j\,\Delta y$)",
        ha='center', fontsize=9.2, fontweight='bold', color=DARK)

ax.text(5.2, 6.45, r"2D Heat FTCS Space-Time Stencil  $T_{i,j}^{n} \rightarrow T_{i,j}^{n+1}$",
        ha='center', va='center', fontsize=11.5, fontweight='bold', color=NAVY)
ax.set_xlim(-0.4, 11.2)
ax.set_ylim(0.1, 6.8)
plt.tight_layout()
plt.savefig(os.path.join(DIR, "fig_heat_grid_ftcs.png"), dpi=300)
plt.close(fig)

print("All 10 deck figures generated successfully.")
