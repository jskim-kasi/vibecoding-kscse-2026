# Vibe Coding for Solving Scientific & Engineering Problems

**Event**: 2026 KSCSE / KISTI AI · HPC · Quantum Winter School (10th Edition)
**Dates**: December 14–16, 2026 | Mona Yongpyong Resort, Greenpia Condo Rainbow Hall
**Session**: Day 1 (Dec 14, 13:30–16:30, 3 hours)
**Speaker**: Dr. Jongsoo Kim (Principal Researcher, KASI | President, KSCSE | Vice President, KAS)

---

## Directory Structure

```text
vibecoding/
├── .gitignore                         # Ignore OS, cache, compiled binaries, & .pptx
├── README.md                          # This guide
├── requirements.txt                   # Python dependencies (numpy, scipy, matplotlib)
├── reference/
│   ├── schedule_2027.png              # Official Winter School program schedule
│   ├── research_notes.md              # Compiled research notes & benchmarks
│   ├── portrait_jskim.png             # Speaker portrait
│   ├── kvn_yonsei.jpg                 # KVN Yonsei 21m radio telescope photo
│   ├── orion_fig5_coadded_full_and_lines.png  # Real Orion 4-band co-added spectra
│   ├── kffxspec_roofline_rtx3090.png  # Authentic kffxspec RTX 3090 Roofline plot
│   └── kffxspec_realtime_budget.png   # Authentic kffxspec real-time budget plot
├── slides/
│   ├── figures/                       # 300 DPI custom figures & generate_figures.py
│   ├── slides.md                      # 33-slide Marp Markdown deck source
│   └── vibe_coding_lecture_2026.pdf   # Compiled 33-page PDF presentation (from Marp)
└── tutorials/
    ├── 01_hello_world/                # Python Hello World environment check
    ├── 02_gemm_scaling/               # Matrix-matrix multiplication scaling (N = 32 to 512)
    ├── 03_dsp_cw_fft/                 # CW + Gaussian noise time series -> FFT PSD
    ├── 04_ode_kepler/                 # Kepler two-body orbit (Forward Euler vs. RK4)
    ├── 05_2d_poisson/                 # 2D Poisson equation (Jacobi vs. Red-Black SOR)
    ├── 06_2d_heat/                    # 2D Heat equation (explicit FTCS + CFL + energy check)
    └── 07_1d_euler/                   # 1D Euler equations (Sod shock tube HLL vs. exact Riemann)
```

---

## Verified Tutorial Summary

| Tutorial | Problem & Method | Verification Metric (Observed) | Output Plot |
| :---: | :--- | :--- | :--- |
| **T1** | Simple Python `"Hello, World!"` & version check | Prints `"Hello, World!"` & `Python version: 3.12.1` | `—` (terminal check) |
| **T2** | FP32 GEMM ($N = 32\text{ to }512$, $W = 2N^3$): Python, C, BLAS | At $N=512$: Python `0.0628`, C naive `1.97`, BLAS `201.52 GFLOP/s` (`max_diff = 6.10e-05`) | `02_gemm_scaling/gemm_scaling.png` |
| **T3** | CW ($137.5\text{ Hz}$) + Gaussian noise $\to$ Hann FFT | Parseval `rel_err = 0.00e+00`, peak `137.500 Hz`, SNR `19.11 dB` | `03_dsp_cw_fft/cw_fft_psd.png` |
| **T4** | Kepler orbit ($e = 0.6$, 5 periods, $\Delta t = 0.005$) | RK4 `max|dE/E0| = 7.08e-09`, `max|dL/L0| = 3.77e-10` vs. Euler `42.9%` | `04_ode_kepler/kepler_orbit.png` |
| **T5** | 2D Poisson dipole ($128 \times 128$, Dirichlet BC) | SOR: `410` iters (`0.141 s`, `res = 3.87e-07`) vs. Jacobi `20,000` iters | `05_2d_poisson/poisson_2d.png` |
| **T6** | 2D Heat diffusion ($\alpha = 0.01$, Neumann BC) | `484` CFL-safe steps, interior energy drift `2.24e-16` | `06_2d_heat/heat_2d_evolution.png` |
| **T7** | 1D Euler Sod shock tube ($N = 400$, HLL FVM) | `434` steps, $t = 0.20$, $L_1(\rho) = 7.812 \times 10^{-3}$ vs. exact Riemann | `07_1d_euler/sod_shock_tube.png` |

---

## Reproducing All Results

```bash
# Install Python dependencies
pip install -r requirements.txt

# Run all 7 tutorials
python3 tutorials/01_hello_world/hello_python.py
python3 tutorials/02_gemm_scaling/gemm_scaling.py
python3 tutorials/03_dsp_cw_fft/cw_fft_psd.py
python3 tutorials/04_ode_kepler/kepler_orbit.py
python3 tutorials/05_2d_poisson/poisson_2d.py
python3 tutorials/06_2d_heat/heat_2d.py
python3 tutorials/07_1d_euler/sod_shock.py

# Rebuild presentation figures & Marp PDF
python3 slides/figures/generate_figures.py
marp slides/slides.md --pdf --allow-local-files -o slides/vibe_coding_lecture_2026.pdf
```
