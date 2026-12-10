---
marp: true
theme: default
paginate: true
size: 16:9
math: mathjax
footer: "2026 KSCSE/KISTI AI · HPC · Quantum Winter School  |  Vibe Coding for Scientific & Engineering Problems"
style: |
  section {
    background: #ffffff;
    color: #1e293b;
    font-family: Arial, "Helvetica Neue", sans-serif;
    padding: 36px 52px 46px 52px;
    font-size: 20px;
    line-height: 1.38;
    justify-content: flex-start;
  }
  section h1 {
    color: #1b365d;
    font-size: 30px;
    font-weight: 700;
    margin: 0 0 18px 0;
    padding-bottom: 10px;
    border-bottom: 2px solid #1b365d;
  }
  section strong {
    color: #1b365d;
  }
  section ul {
    margin: 6px 0;
    padding-left: 24px;
  }
  section li {
    margin-bottom: 10px;
  }
  footer {
    color: #64748b;
    font-size: 12px;
    left: 52px;
    bottom: 16px;
  }
  section::after {
    color: #64748b;
    font-size: 12px;
    right: 52px;
    bottom: 16px;
    content: "Slide " attr(data-marpit-pagination) " / " attr(data-marpit-pagination-total);
  }
  .cols {
    display: grid;
    grid-template-columns: 46% 52%;
    gap: 2%;
    align-items: center;
    margin-top: 4px;
  }
  .cols-title {
    display: grid;
    grid-template-columns: 54% 44%;
    gap: 2%;
    align-items: center;
  }
  .cols-speaker {
    display: grid;
    grid-template-columns: 68% 30%;
    gap: 2%;
    align-items: center;
    margin-top: 4px;
  }
  .cols-kvn {
    display: grid;
    grid-template-columns: 42% 56%;
    gap: 2%;
    align-items: center;
  }
  .cols-t1 {
    display: grid;
    grid-template-columns: 48% 50%;
    gap: 2%;
    align-items: start;
  }
  .img-box {
    text-align: center;
  }
  .img-box img {
    max-width: 100%;
    max-height: 480px;
    object-fit: contain;
  }
  .img-full {
    text-align: center;
    margin-top: 4px;
  }
  .img-full img {
    max-width: 100%;
    max-height: 455px;
    object-fit: contain;
  }
  .caption {
    color: #64748b;
    font-size: 13px;
    font-style: italic;
    margin-top: 4px;
    text-align: center;
  }
  .prompt-box {
    background: #f4f6f9;
    border: 1px solid #cbd5e1;
    border-left: 6px solid #1b365d;
    padding: 14px 18px;
    margin-top: 10px;
    font-family: "Courier New", Menlo, monospace;
    font-size: 15.5px;
    line-height: 1.35;
    white-space: pre-wrap;
    color: #1e293b;
  }
  .prompt-label {
    font-family: Arial, sans-serif;
    font-size: 13px;
    font-weight: 700;
    color: #1b365d;
    margin-bottom: 6px;
    letter-spacing: 0.4px;
  }
  .meta-line {
    font-size: 17.5px;
    margin: 4px 0;
  }
  .meta-line p {
    margin: 2px 0;
  }
  .verify-line {
    font-size: 16.5px;
    color: #475569;
    margin: 4px 0 8px 0;
  }
  .verify-line p {
    margin: 2px 0 6px 0;
  }
  .takeaway {
    margin-top: 8px;
    font-size: 17px;
    line-height: 1.35;
  }
  .takeaway .main {
    color: #1b365d;
    font-weight: 700;
    margin-bottom: 4px;
  }
  .callout {
    background: #f4f6f9;
    border: 1px solid #cbd5e1;
    padding: 14px 20px;
    margin-top: 18px;
    font-size: 18px;
    font-weight: 700;
    color: #1b365d;
  }
  table {
    width: 100%;
    border-collapse: collapse;
    font-size: 15.5px;
    margin-top: 6px;
  }
  th {
    background: #1b365d;
    color: #ffffff;
    text-align: left;
    padding: 10px 12px;
    border: 1px solid #cbd5e1;
  }
  td {
    padding: 9px 12px;
    border: 1px solid #cbd5e1;
    vertical-align: middle;
  }
  tr:nth-child(even) td {
    background: #f4f6f9;
  }
  .eq-block {
    font-size: 16.5px;
    margin: 4px 0;
    line-height: 1.45;
  }
  .eq-block p {
    margin: 2px 0;
  }
  .title-band {
    border-top: 3px solid #1b365d;
    border-bottom: 2px solid #1b365d;
    padding: 34px 0;
    margin: auto 0;
  }
  .title-kicker {
    color: #64748b;
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 14px;
  }
  .title-main {
    color: #1b365d;
    font-size: 35px;
    font-weight: 700;
    line-height: 1.18;
    margin-bottom: 20px;
  }
  .title-speaker {
    color: #1e293b;
    font-size: 26px;
    font-weight: 700;
    margin-bottom: 10px;
  }
  .title-affil {
    color: #1e293b;
    font-size: 18.5px;
    line-height: 1.45;
    margin-bottom: 18px;
  }
  .title-meta {
    color: #64748b;
    font-size: 16px;
  }
  .title-portrait img {
    max-height: 410px;
    border: 1px solid #cbd5e1;
  }
  .cols-t7 {
    display: grid;
    grid-template-columns: 57% 41%;
    gap: 2%;
    align-items: center;
    margin-top: 4px;
  }
  .small-list {
    font-size: 16.5px;
    line-height: 1.36;
  }
  .compact-table table {
    font-size: 14.5px;
    line-height: 1.28;
    margin-top: 4px;
  }
  .compact-table th {
    padding: 8px 11px;
  }
  .compact-table td {
    padding: 7px 11px;
  }
  .terminal-box {
    background: #0f172a;
    color: #e2e8f0;
    border-left: 6px solid #059669;
    padding: 14px 18px;
    font-family: "Courier New", Menlo, monospace;
    font-size: 14.5px;
    line-height: 1.38;
    white-space: pre-wrap;
    margin-bottom: 10px;
  }
  .terminal-label {
    font-family: Arial, sans-serif;
    font-size: 12.5px;
    font-weight: 700;
    color: #34d399;
    margin-bottom: 6px;
    letter-spacing: 0.4px;
  }
---

<!-- _paginate: false -->
<!-- _footer: "" -->

<div class="title-band">
<div class="cols-title">
  <div>
    <div class="title-kicker">2026 KSCSE / KISTI AI &middot; HPC &middot; Quantum Winter School (10th Edition)</div>
    <div class="title-main">Vibe Coding for Solving<br>Scientific &amp; Engineering Problems</div>
    <div class="title-speaker">Dr. Jongsoo Kim</div>
    <div class="title-affil">Principal Researcher, Korea Astronomy and Space Science Institute (KASI)</div>
    <div class="title-meta">December 14, 2026 (13:30&ndash;16:30) &nbsp;|&nbsp; Mona Yongpyong Resort &nbsp;|&nbsp; jskim@kasi.re.kr</div>
  </div>
  <div class="img-box">
    <img src="figures/fig_vibe_loop.png" style="max-height: 430px;">
    <div class="caption" style="font-style: normal; font-weight: 700; color: #1b365d; margin-top: 6px;">Lecture Highlight: The 2026 Scientific Vibe Coding &rarr; Agentic Engineering Loop</div>
  </div>
</div>
</div>

---

# Speaker Introduction — Dr. Jongsoo Kim

<div class="cols-speaker">
<div style="font-size: 17.5px; line-height: 1.38;">

- **Affiliation:** Principal Researcher, Korea Astronomy and Space Science Institute (KASI) &nbsp;|&nbsp; `jskim@kasi.re.kr`
- **Society Leadership:** President, Korean Society for Computational Science and Engineering (KSCSE / 한국계산과학공학회); Vice President, Korean Astronomical Society (KAS / 한국천문학회, 2026–present)
- **Education & Career:** Ph.D. (1998) Astronomy, Seoul National University; Postdoc at NCSA (UIUC, 2000–2002); Sponsored Researcher at Cavendish Lab (Cambridge, 2008–2010)
- **Research Focus:** Numerical astrophysics — instabilities, interstellar turbulence, star formation, and GPU radio-astronomy instrumentation
- **Honors & Awards:** Award for Young Astronomer (Korean Astronomical Society, 2002 / 젊은천문학자상); Scientist & Engineer of the Month (2003, 이달의 과학기술자상 — renamed 대한민국 과학기술인상 in 2026); Breakthrough Prize (2020, EHT first black hole image)
- **International Projects:** Korean ALMA PI (leading GPU spectrometer development with NAOJ); Board Member (former Chair), JCMT & East Asian Observatory (EAO)

</div>
<div class="img-box title-portrait">
  <img src="../reference/portrait_jskim.png">
</div>
</div>

---

# What is Vibe Coding? Meaning, Origin & Future

<div class="cols">
<div>

- **Meaning of "Vibe":** From intuition, feeling, or atmosphere — you steer software by describing intent and "feel" in plain language rather than typing syntax line by line.
- **Origin (Feb 2, 2025):** Coined by Andrej Karpathy (OpenAI co-founder, ex-Tesla AI): *"fully give in to the vibes... forget that the code even exists."*
- **Cultural Milestone:** Named Collins English Dictionary Word of the Year (2025).
- **2026 Evolution — Agentic Engineering:** Casual vibes work for prototypes, but scientific & HPC code requires automated tests, conservation checks, and Continuous Integration / Continuous Delivery.
- **Future Prospects:** Multi-agent teams, self-healing simulations, and domain scientists building production-grade HPC tools 5–10x faster.

</div>
<div class="img-box">
<img src="figures/fig_vibe_loop.png">
<div class="caption">The 2026 Scientific Vibe Coding → Agentic Engineering Loop</div>
</div>
</div>

---

# AI Intelligence & Coding Index (Late 2026)

<div class="cols">
<div>

- **Artificial Analysis Intelligence Index v5.0:** Normalized 0–100 composite across Knowledge (25%), Coding (25%), Science (25%), and General Reasoning (25%).
- **Frontier & Fast-Tier Leaders:** Claude Fable 5.2 (64.8), GPT-6.2 Astra (62.2), and Gemini 4 Neon (61.6) lead complex reasoning, while Gemini 4 Hydrogen (54.0) offers strong speed/cost efficiency.
- **Open-Weights & Efficiency:** Nemotron 3 Ultra (48.2), Kimi K3.1 Pro (46.6), and GLM-5.4 (42.0) lead open-weight alternatives for local or low-cost deployment.
- **Takeaway for Scientists:** Even mid-tier models write clean Python/C/CUDA; reserve top-tier reasoning for architecture & subtle bugs.

</div>
<div class="img-box">
<img src="figures/fig_ai_intelligence_index.png">
</div>
</div>

---

# AI Speed, Cost & The Reasoning Tax

<div class="img-full">
<img src="figures/fig_speed_cost_pareto.png">
</div>

<div class="takeaway">
<div class="main">✓ Internal "Thinking" Adds Wait Time &amp; Cost: Deep-reasoning models add 20–70s wait time and 5–10x more billed tokens (internal thinking + visible output).</div>
<div>✓ Smart Model Routing: Use a fast model (Gemini Hydrogen) for routine edits and save deep-reasoning models (Gemini Neon) for hard math &amp; architecture.</div>
</div>

---

# Vibe Coding Tools I: CLI & Terminal Agents

<div class="cols">
<div>

- **Claude Code (Anthropic):** Run `claude` in your repository — deep codebase comprehension, multi-file edits, and test execution (`claude "fix CFL bug"`).
- **OpenAI Codex CLI:** Run `codex` — OS-sandboxed shell execution, multimodal image input, and `codex cloud` background handoff.
- **Antigravity CLI (agy):** Run `agy` — lightweight TUI with subagents, slash commands (`/plan`, `/compact`), Skills, and MCP (see Day 2 Session 4!).
- **OpenCode (MIT OSS):** Run `opencode` — model-agnostic TUI supporting 200+ cloud providers + local Ollama/vLLM.
- **Why Scientists Love CLIs:** Run directly inside SSH sessions on HPC login/GPU nodes without X11/GUI lag.

</div>
<div class="img-box">
<img src="figures/fig_cli_hpc_workflow.png">
<div class="caption">CLI Agents Run Directly Where Your HPC Data &amp; GPUs Live</div>
</div>
</div>

---

# Vibe Coding Tools II: Vendor Desktop Applications

| Dimension | Google Antigravity 2.0 | Anthropic Claude Desktop | OpenAI ChatGPT Desktop |
| :--- | :--- | :--- | :--- |
| **Coding Surface** | Agentic desktop app (chat canvas, artifacts & auxiliary pane) | Dedicated **Code tab** (multi-session + live diff) | Unified **Chat / Work / Codex** command center |
| **Execution & SSH** | Local sandbox, **Connect over SSH**, subagents & QA | Local, **remote SSH/WSL** & Git worktrees | Local, Git worktrees & **Codex Cloud** |
| **Ecosystem & OS** | Skills, Rules, Hooks, MCP; macOS, Windows, Linux | `CLAUDE.md`, Hooks, MCP; macOS, Windows (Linux beta) | Plugins, PR review, schedules; macOS, Windows |

- **Why Desktop Apps for Local Tasks?** For local AI tasks, desktop apps are richer than terminal CLIs and lighter than full IDEs—offering visual diffs, plot/Markdown previews, file drag-and-drop, and parallel agent threads.
- **Where Each Tier Shines:** Use **Desktop Apps** on your workstation for local prototyping, analysis, and multi-agent tasks; use **CLIs** (Slide 6) on HPC/GPU SSH nodes or **IDEs** (Slide 8) for heavy code editing.

---

# Vibe Coding Tools III: AI-Native & Extensible IDEs

<div class="cols">
<div>

- **VS Code (+ Official AI Extensions):** Industry-standard extensible editor; all three major AI vendors provide official **VS Code extensions**—**Claude Code** (Anthropic), **Codex** (OpenAI), and **Antigravity** (Google)—alongside GitHub Copilot and open-source extensions like Cline.
- **Cursor:** AI-native VS Code fork featuring multi-file Composer, codebase indexing, and predictive tab-completion.
- **Windsurf:** AI-native VS Code fork built around proactive *Flows* that anticipate multi-file edits.
- **Practical Rule (Remote GPU Workflow):** IDEs support **Remote-SSH** — e.g., connect **VS Code + Remote-SSH** with your preferred AI extension (**Claude Code**, **Codex**, or **Antigravity**) directly to a GPU server for heavy code development & visual plotting.

</div>
<div class="img-box">
<img src="figures/fig_tools_quadrant.png">
<div class="caption">2026 Vibe Coding Tools: Organized by Interface Tier (Equal Standing per Tier)</div>
</div>
</div>

---

# Real-World Showcase: kffxspec GPU Spectrometer (KASI)

- **Production KVN Radio Astronomy Spectrometer (v1.4.0 — 13,084 Lines of Code):** Two-stage 512-branch FFX Remez Polyphase Filter Bank (`cuFFTDx`), up to 32.768 Gbps zero-drop VDIF UDP, 81,920 ch/window (1.31M total), Full Stokes + Stage 5 GPU quantization correction.
- **Built with Agentic Workflows:** 4.88x real-time (256-br) and 1.71x–3.33x real-time (512-br + QC) on a single NVIDIA RTX 3090, complete with 6 scientific self-tests & 33-step M&C test suite.

<div class="cols" style="grid-template-columns: 49% 49%; gap: 2%; margin-top: 6px; align-items: center;">
  <div class="img-box">
    <img src="../reference/kffxspec_roofline_rtx3090.png" style="max-height:315px; width:100%; object-fit:contain;">
  </div>
  <div class="img-box">
    <img src="../reference/kffxspec_realtime_budget.png" style="max-height:315px; width:100%; object-fit:contain;">
  </div>
</div>

---

# KVN Yonsei 21m Telescope & Real Orion Spectral Output

<div class="cols-kvn">
<div class="img-box">
  <img src="../reference/kvn_yonsei.jpg" style="max-height:420px;">
</div>
<div class="img-box">
  <img src="../reference/orion_fig5_coadded_full_and_lines.png" style="max-height:430px;">
</div>
</div>

<div class="takeaway">
<div class="main">Left: KVN Yonsei 21m Radio Telescope (Seoul) &nbsp;|&nbsp; Right: Real 4-Band Co-Added Orion Spectra (kffxspec + Stage 5 QC)</div>
<div>Simultaneous 22 GHz H₂O, 43 GHz SiO/CH₃OH, 86 GHz SiO, and 115 GHz ¹²CO lines (50–1998 MHz, 25 kHz resolution; red = raw, blue = with QC).</div>
</div>

---

# Hands-On Setup: AI Tool + Python Environment

- **Step 1 — Choose One AI Coding Tool (Desktop App Recommended):** Install a **Desktop App** (**Google Antigravity 2.0**, **Claude Desktop**, or **ChatGPT Desktop**) for local hands-on work with built-in plot previews & diffs — or use a **CLI** (`claude`, `codex`, `agy`, `opencode`) or **VS Code** (+ AI extension).
- **Step 2 — Verify Your Python Stack:** Ensure `python3` with `numpy`, `scipy`, and `matplotlib` works:
  `python3 -c "import numpy, scipy, matplotlib; print('OK')"`
- **Step 3 — Remote SSH Option (If Local Setup Fails):** Connect via `ssh <user>@<server>` to a pre-configured workshop/lab server with Python & CLI AI tools already installed.
- **Step 4 — Create Your Working Directory:** `mkdir -p ~/vibecoding_lab && cd ~/vibecoding_lab` and test a quick prompt before Tutorial 1.

<div class="callout">
Quick Check: Can you run Python, generate a PNG plot, and invoke your AI assistant? Once ready, let's start Tutorial 1!
</div>

---

# Git & GitHub with AI Agents: Undo Edits & Share Code

<div style="font-size: 23px; line-height: 1.45;">

- **Undo Mistakes Safely:** AI agents can change many files quickly — if an edit breaks your code, Git lets you roll back to a working version or test new ideas on a separate branch.
- **Share & Reproduce Research:** Upload your verified code, reports, and plots to **GitHub** so colleagues or students can download and reproduce your exact results.
- **Review Changes Visually:** Check what the AI modified in your tool's diff view or VS Code's Source Control panel before saving a checkpoint.
- **Use Plain English (No Commands Needed):** You don't have to memorize Git commands — just ask your AI assistant (*"Show what changed"*, *"Save a checkpoint"*, or *"Undo my last edit"*).

</div>

<div class="callout" style="font-size: 20px; margin-top: 22px;">
✓ Golden Rule: Always save a working Git checkpoint <em>before</em> asking an AI agent to make large changes.
</div>

---

# Markdown: The Native Language of AI Documentation

<div class="cols">
<div>

- **Why Markdown?** LLMs are trained heavily on Markdown — they read, structure, and emit it with near-zero formatting errors.
- **Core Scientific Syntax:** Headings (`#`), fenced code blocks (` ```python `), tables, LaTeX math (`$E = mc^2$`), and relative image links `![](plot.png)`.
- **Diagrams as Code:** Mermaid flowcharts & sequence diagrams render natively on GitHub, VS Code, and Antigravity.
- **One-Command Export:** Convert `REPORT.md` or `slides.md` to PDF, DOCX, or HTML using `marp`, `pandoc`, VS Code, or GitHub.

</div>
<div class="img-box">
<img src="figures/fig_markdown_preview.png">
<div class="caption">Plain-Text Markdown Renders Cleanly Across GitHub, IDEs, and PDFs</div>
</div>
</div>

---

# Hands-On Tutorial Plan

<div class="compact-table">

| # | Tutorial | Brief Description & Output |
| :--- | :--- | :--- |
| **T1** | **Python 'Hello World'** | Generate and run `hello_python.py` to print `"Hello, World!"` and verify Python setup. |
| **T2** | **Matrix Multiplication (FP32)** | Compare Pure Python, C naive & NumPy/BLAS scaling ($N=32\text{ to }512$, $W = 2N^3$ FLOPs). |
| **T3** | **Simple DSP (CW + Noise → FFT)** | Recover a buried sine wave via Hann-windowed FFT, check Parseval's theorem & plot PSD. |
| **T4** | **Kepler Two-Body Orbit (ODE)** | Compare Forward Euler and 4th-order RK4 on orbital closure and energy conservation. |
| **T5** | **2D Poisson Equation (PDE)** | Solve dipole electrostatics (`∇²φ = ρ`) via Jacobi vs. Red-Black SOR; plot potential & E-field. |
| **T6** | **2D Heat Equation (PDE)** | Evolve 2D diffusion via CFL-safe explicit FTCS with Neumann BCs & check energy conservation. |
| **T7** | **1D Euler Equations (FVM)** | Solve the Sod shock tube (`γ = 1.4`) with HLL Riemann flux & compare vs. exact Riemann solution. |

</div>

- **Plan-First Iterative Protocol (T2–T7):** **(1) Ask AI for a Plan + Choices** → **(2) Review & Choose** → **(3) Generate & Verify** → **(4) Iterate & Visualize**.

---

# T1: Python 'Hello World'

<div class="cols-t1">
<div class="prompt-box" style="margin-top:0; font-size:16.5px;">
<div class="prompt-label">AI PROMPT</div>In `01_hello_world/`, write and run `hello_python.py` to print "Hello, World!" and the Python version.</div>
<div>
<div class="terminal-box">
<div class="terminal-label">GENERATED CODE &amp; TERMINAL VERIFICATION</div>import sys

def main():
    print("Hello, World!")
    print(f"Python version: {sys.version.split()[0]}")

if &#95;&#95;name&#95;&#95; == "&#95;&#95;main&#95;&#95;":
    main()

$ python3 hello_python.py
Hello, World!
Python version: 3.12.1</div>
<div class="takeaway" style="font-size:15.5px;">
<div class="main">✓ Confirms your AI tool creates files cleanly and Python runs in your environment.</div>
<div>✓ Starting in T2, each exercise adds numerical verification gates + 1D/2D plots.</div>
</div>
</div>
</div>

---

# T2: Matrix-Matrix Multiplication Scaling — Prompt

<div class="meta-line" style="font-size:15.5px;">

**Why $2N^3$ FLOPs?** For $C = AB$, each $C_{ij} = \sum_{k=0}^{N-1} A_{ik} B_{kj}$ uses **$N$ multiplications + $(N-1)$ additions** $= 2N - 1$ FLOPs ($\approx 2N$).

**Total Work &amp; Speed:** Across $N^2$ entries of $C$, $\;W = N^2(2N - 1) = 2N^3 - N^2 \approx 2N^3\text{ FLOPs}$, and $\;\text{GFLOP/s} = \dfrac{2N^3}{t \times 10^9}$.

</div>
<div class="verify-line" style="font-size:15.0px;">

**Gate:** $\max|C_{\text{py}} - C_{\text{blas}}| < 5\times 10^{-3}$ across $N = 32, 64, 128, 256, 512$ (and analytical C check)

</div>

<div class="prompt-box" style="font-size:16px; padding:14px 18px;">
<div class="prompt-label">AI PROMPT (PLAN-FIRST + ITERATE)</div>In `02_gemm_scaling/`, benchmark FP32 matrix multiplication (N = 32 to 512) in Pure Python, C, and NumPy/BLAS.
Phase 1 — Plan first: Propose a timing and verification plan; wait for my approval.
Phase 2 — Run the benchmark, check accuracy, and save `gemm_scaling.png`.</div>

---

# T2: FP32 Matrix Multiplication Scaling — Result

<div class="img-full">
<img src="../tutorials/02_gemm_scaling/gemm_scaling.png">
</div>

<div class="takeaway">
<div class="main">✓ Measured FP32 at N=512 (W = 2.68×10⁸ FLOPs): Pure Python = 0.063 GFLOP/s → C Naive = 1.97 → NumPy/BLAS = 201.5 GFLOP/s.</div>
<div>✓ All Python outputs match NumPy/BLAS within 6.10×10⁻⁵ (FP32 precision); NumPy runs ~3,200× faster than Pure Python loops.</div>
</div>

---

# T3: Simple DSP (CW + Noise → FFT) — Prompt

<div class="meta-line">

**Problem & Physics:** $x(t) = A\sin(2\pi f_0 t) + \mathcal{N}(0, \sigma^2)$ &nbsp;($f_0 = 137.5\text{ Hz},\; A = 0.25,\; \sigma = 1.0,\; f_s = 1024\text{ Hz}$)

</div>
<div class="verify-line">

**Verification Gate:** Parseval's theorem (time-domain power == frequency-domain power) &amp; coherent FFT SNR gain

</div>

<div class="prompt-box" style="font-size:16px; padding:14px 18px;">
<div class="prompt-label">AI PROMPT (PLAN-FIRST + ITERATE)</div>In `03_dsp_cw_fft/`, recover a weak 137.5 Hz sine wave buried in Gaussian noise using FFT.
Phase 1 — Plan first: Propose a windowing and Parseval check plan; wait for my approval.
Phase 2 — Implement, verify power and SNR, and save `cw_fft_psd.png`.</div>

---

# T3: CW + Gaussian Noise FFT Spectrum — Result

<div class="img-full">
<img src="../tutorials/03_dsp_cw_fft/cw_fft_psd.png">
</div>

<div class="takeaway">
<div class="main">✓ Parseval relative error = 0.00e+00 &nbsp;|&nbsp; Peak detected at exactly 137.500 Hz with 19.11 dB SNR above noise floor.</div>
<div>✓ Demonstrates coherent integration gain in FFT spectrometers — the exact foundation behind kffxspec.</div>
</div>

---

# T4: ODE Integrators — Forward Euler & 4th-Order Runge–Kutta (RK4)

- **First-Order System:** Convert $\dfrac{d^2\mathbf{r}}{dt^2} = \mathbf{a}(\mathbf{r}) = -\dfrac{\mu\,\mathbf{r}}{|\mathbf{r}|^3}$ into state vector $\mathbf{y} = (\mathbf{r}, \mathbf{v})^T$:
  $$\frac{d\mathbf{y}}{dt} = \mathbf{f}(\mathbf{y}) = \begin{bmatrix}\mathbf{v} \\ \mathbf{a}(\mathbf{r})\end{bmatrix}$$

- **1. Forward Euler ($\mathcal{O}(\Delta t)$ global error, 1 evaluation/step):**
  $$\mathbf{r}_{n+1} = \mathbf{r}_n + \Delta t\,\mathbf{v}_n, \qquad \mathbf{v}_{n+1} = \mathbf{v}_n + \Delta t\,\mathbf{a}(\mathbf{r}_n)$$
  Uses only the initial slope at $t_n$ — simple, but truncation errors accumulate systematically so orbits spiral outward.

- **2. 4th-Order Runge–Kutta / RK4 ($\mathcal{O}(\Delta t^4)$ global error, 4 evaluations/step):**
  $$\mathbf{y}_{n+1} = \mathbf{y}_n + \frac{\Delta t}{6}\!\left(\mathbf{k}_1 + 2\mathbf{k}_2 + 2\mathbf{k}_3 + \mathbf{k}_4\right), \quad \begin{cases}\mathbf{k}_1 = \mathbf{f}(\mathbf{y}_n), \;\; \mathbf{k}_2 = \mathbf{f}\!\left(\mathbf{y}_n + \frac{\Delta t}{2}\mathbf{k}_1\right) \\ \mathbf{k}_3 = \mathbf{f}\!\left(\mathbf{y}_n + \frac{\Delta t}{2}\mathbf{k}_2\right), \;\; \mathbf{k}_4 = \mathbf{f}(\mathbf{y}_n + \Delta t\,\mathbf{k}_3)\end{cases}$$
  Samples slopes at start, midpoint ($\times 2$), and endpoint — reducing error by $16\times$ whenever $\Delta t$ is halved.

---

# T4: Kepler Two-Body Orbit (ODE) — Prompt

<div class="meta-line">

**Problem & Physics:** $\dfrac{d^2\mathbf{r}}{dt^2} = -\dfrac{\mu\,\mathbf{r}}{|\mathbf{r}|^3}$ &nbsp;($\mu = 1,\; e = 0.6,\; 5\text{ orbits},\; \Delta t = 0.005$)

</div>
<div class="verify-line">

**Verification Gate:** Orbit closure + relative energy drift $|\Delta E / E_0|$ &amp; angular momentum error $|\Delta L / L_0|$

</div>

<div class="prompt-box" style="font-size:16px; padding:14px 18px;">
<div class="prompt-label">AI PROMPT (PLAN-FIRST + ITERATE)</div>In `04_ode_kepler/`, simulate a 2D Kepler orbit (e = 0.6, 5 orbits) with Forward Euler and RK4.
Phase 1 — Plan first: Propose an integration and conservation-check plan; wait for my approval.
Phase 2 — Implement, compare energy and angular momentum drift, and save `kepler_orbit.png`.</div>

---

# T4: Kepler Two-Body Orbit — Result

<div class="img-full">
<img src="../tutorials/04_ode_kepler/kepler_orbit.png">
</div>

<div class="takeaway">
<div class="main">✓ Forward Euler spirals outward (|ΔE/E₀| = 42.9%, |ΔL/L₀| = 13.9%); RK4 achieves 7.08×10⁻⁹ energy error and 3.77×10⁻¹⁰ L_z error.</div>
<div>✓ Key Lesson: Never trust a simulation just because it runs — always check physical conservation laws.</div>
</div>

---

# T5: 2D Poisson Equation & Square Grid Discretization

<div class="cols" style="grid-template-columns: 51% 47%; gap: 2%; align-items: center;">
<div class="small-list" style="font-size:15.5px; line-height:1.35;">

- **Poisson PDE:** $\;\nabla^2\phi = \dfrac{\partial^2\phi}{\partial x^2} + \dfrac{\partial^2\phi}{\partial y^2} = \rho(x, y)$ on square $[0, 1]^2$ ($\phi = 0$ on boundary)
- **Square Grid &amp; $(i, j, k)$ Indices ($N=128,\; \Delta x = \Delta y = \frac{1}{N-1}$):**
  - $i = 0,\dots,N-1$ ($x$-col, $x_i = i\Delta x$); $\;j = 0,\dots,N-1$ ($y$-row, $y_j = j\Delta y$)
  - Superscript $(k)$ = iterative sweep counter ($1 \le i, j \le N-2$ interior)
- **5-Point Stencil Discretization:**
  - **Jacobi:** $\;\phi_{i,j}^{(k+1)} = \frac{1}{4}\!\left[\phi_{i+1,j}^{(k)} + \phi_{i-1,j}^{(k)} + \phi_{i,j+1}^{(k)} + \phi_{i,j-1}^{(k)} - \Delta x^2 \rho_{i,j}\right]$
  - **SOR** ($\omega = \frac{2}{1+\sin(\pi/N)}$):
    $$\phi_{i,j}^{(k+1)} = (1-\omega)\phi_{i,j}^{(k)} + \frac{\omega}{4}\!\left[\phi_{i+1,j}^{(k)} + \phi_{i-1,j}^{(k+1)} + \phi_{i,j+1}^{(k)} + \phi_{i,j-1}^{(k+1)} - \Delta x^2 \rho_{i,j}\right]$$

</div>
<div class="img-box">
<img src="figures/fig_poisson_grid_stencil.png">
</div>
</div>

---

# T5: 2D Poisson Equation (Jacobi vs. SOR) — Prompt

<div class="meta-line">

**Problem &amp; Physics:** Solve $\nabla^2\phi = \rho(x, y)$ for a smooth Gaussian dipole on $[0, 1]^2$ ($128 \times 128$ square grid, $\phi = 0$ on $\partial[0,1]^2$)

</div>
<div class="verify-line">

**Verification Gate:** $L_2$ residual $\|\nabla^2\phi - \rho\|_2 < 10^{-6}$ and iteration/wall-time speedup (Jacobi vs. Red-Black SOR)

</div>

<div class="prompt-box" style="font-size:16px; padding:14px 18px;">
<div class="prompt-label">AI PROMPT (PLAN-FIRST + ITERATE)</div>In `05_2d_poisson/`, solve the 2D Poisson equation for a dipole on a 128x128 grid using Jacobi vs. Red-Black SOR.
Phase 1 — Plan first: Propose a solver and residual-check plan; wait for my approval.
Phase 2 — Implement, compare speed and convergence, and save `poisson_2d.png`.</div>

---

# T5: 2D Poisson Potential & Convergence — Result

<div class="img-full">
<img src="../tutorials/05_2d_poisson/poisson_2d.png">
</div>

<div class="takeaway">
<div class="main">✓ Red-Black SOR (ω = 1.9517) converges in 410 iterations (0.14 s, res = 3.87×10⁻⁷) vs. Jacobi 20,000 iters (1.00 s, res = 1.61×10⁻⁶).</div>
<div>✓ 2D potential heatmap + equipotential contours + E = −∇φ streamlines provide immediate physical sanity check.</div>
</div>

---

# T6: 2D Heat Equation — Grid & Finite-Difference Derivation

<div class="cols-t7">
<div class="small-list">

- **2D Heat PDE:** $\;\dfrac{\partial T}{\partial t} = \alpha\!\left(\dfrac{\partial^2 T}{\partial x^2} + \dfrac{\partial^2 T}{\partial y^2}\right)$
- **Grid & Indices $(i, j, n)$:** $x_i = i\,\Delta x$, $y_j = j\,\Delta y$, and **time-step index $n$** ($t_n = n\,\Delta t$).
- **Step 1 — Forward Difference in Time ($\mathcal{O}(\Delta t)$):**
  $$\frac{\partial T}{\partial t}\Big|_{i,j}^n \approx \frac{T_{i,j}^{n+1} - T_{i,j}^{n}}{\Delta t}$$
- **Step 2 — Central 2nd Difference in Space ($\mathcal{O}(\Delta x^2)$, $\Delta x = \Delta y$):**
  $$\nabla^2 T\Big|_{i,j}^n \approx \frac{T_{i+1,j}^n + T_{i-1,j}^n + T_{i,j+1}^n + T_{i,j-1}^n - 4T_{i,j}^n}{\Delta x^2}$$
- **Step 3 — Rearrange for $T_{i,j}^{n+1}$ (FTCS, $r = \frac{\alpha\Delta t}{\Delta x^2} \le \frac{1}{4}$):**
  $$T_{i,j}^{n+1} = T_{i,j}^{n} + r\!\left[T_{i+1,j}^{n} + T_{i-1,j}^{n} + T_{i,j+1}^{n} + T_{i,j-1}^{n} - 4T_{i,j}^{n}\right]$$

</div>
<div class="img-box">
<img src="figures/fig_heat_grid_ftcs.png">
</div>
</div>

---

# T6: 2D Heat Equation — Finite Difference & Prompt

<div class="eq-block" style="font-size:15.5px; line-height:1.35;">

**Heat PDE:** $\;\dfrac{\partial T}{\partial t} = \alpha\!\left(\dfrac{\partial^2 T}{\partial x^2} + \dfrac{\partial^2 T}{\partial y^2}\right)$ &nbsp;($\alpha = 0.01$ on $[0, 1]^2$)

**FTCS FD:** &nbsp; $T_{i,j}^{n+1} = T_{i,j}^{n} + r\!\left[T_{i+1,j}^{n} + T_{i-1,j}^{n} + T_{i,j+1}^{n} + T_{i,j-1}^{n} - 4T_{i,j}^{n}\right], \quad r = \frac{\alpha\,\Delta t}{\Delta x^2} \le \frac{1}{4}$

**Neumann BC ($\partial T/\partial n = 0$):** &nbsp; $T_{\text{boundary}} = T_{\text{adjacent interior}}$ &nbsp;(insulated walls, zero heat flux)

</div>
<div class="verify-line" style="font-size:15.5px; margin:2px 0 6px 0;">

**Verification Gate:** CFL stability ($\Delta t = 0.8\,\Delta x^2 / 4\alpha$) &amp; total thermal energy conservation $< 10^{-12}$

</div>

<div class="prompt-box" style="font-size:15.5px; padding:12px 16px; margin-top:6px;">
<div class="prompt-label">AI PROMPT (PLAN-FIRST + ITERATE)</div>In `06_2d_heat/`, simulate 2D heat diffusion with insulated walls using explicit FTCS.
Phase 1 — Plan first: Propose a CFL, boundary, and energy-check plan; wait for my approval.
Phase 2 — Evolve to t = 0.60, verify energy conservation, and save `heat_2d_evolution.png`.</div>

---

# T6: 2D Heat Diffusion Evolution — Result

<div class="img-full">
<img src="../tutorials/06_2d_heat/heat_2d_evolution.png">
</div>

<div class="takeaway">
<div class="main">✓ 484 CFL-safe time steps (r = 0.200 ≤ 0.25); interior thermal energy conserved to 2.24×10⁻¹⁶ (machine precision).</div>
<div>✓ 2D multi-frame sequence clearly visualizes smoothing of steep thermal gradients toward equilibrium.</div>
</div>

---

# T7: 1D Euler Equations & HLL Riemann Scheme

<div class="cols-t7">
<div class="small-list">

- **Conservation Law:** $\;\dfrac{\partial \mathbf{U}}{\partial t} + \dfrac{\partial \mathbf{F}(\mathbf{U})}{\partial x} = 0\;$ ($\gamma = 1.4$)
- **State &amp; Flux Vectors:**
  $$\mathbf{U} = \begin{bmatrix}\rho \\ \rho u \\ E\end{bmatrix}, \quad \mathbf{F}(\mathbf{U}) = \begin{bmatrix}\rho u \\ \rho u^2 + P \\ (E + P)u\end{bmatrix}, \quad E = \frac{P}{\gamma - 1} + \frac{1}{2}\rho u^2$$
- **Finite-Volume Update:** $\;\mathbf{U}_i^{n+1} = \mathbf{U}_i^n - \dfrac{\Delta t}{\Delta x}\!\left(\mathbf{F}_{i+1/2} - \mathbf{F}_{i-1/2}\right)$
- **HLL Flux (Harten–Lax–van Leer):**<br>
  $S_L = \min(u_L - c_L,\, u_R - c_R),\;$ $S_R = \max(u_L + c_L,\, u_R + c_R)$
  $$\mathbf{F}^{\text{HLL}}_{i+1/2} = \begin{cases} \mathbf{F}_L, & S_L \ge 0 \\ \dfrac{S_R\mathbf{F}_L - S_L\mathbf{F}_R + S_L S_R(\mathbf{U}_R - \mathbf{U}_L)}{S_R - S_L}, & S_L < 0 < S_R \\ \mathbf{F}_R, & S_R \le 0 \end{cases}$$

</div>
<div class="img-box">
<img src="figures/fig_hll_riemann.png">
</div>
</div>

---

# T7: 1D Euler Equations (Sod Shock Tube) — Prompt

<div class="meta-line">

**Initial Condition (Sod):** Left ($x < 0.5$): $\rho = 1.0,\; u = 0,\; P = 1.0$ &nbsp;|&nbsp; Right ($x \ge 0.5$): $\rho = 0.125,\; u = 0,\; P = 0.1$

</div>
<div class="verify-line">

**Verification Gate:** Compare shock, contact discontinuity &amp; rarefaction wave against exact Riemann solver

</div>

<div class="prompt-box" style="font-size:16px; padding:14px 18px;">
<div class="prompt-label">AI PROMPT (PLAN-FIRST + ITERATE)</div>In `07_1d_euler/`, solve the 1D Euler Sod shock tube with a finite-volume Riemann solver.
Phase 1 — Plan first: Propose choices for Riemann flux, reconstruction, and CFL; wait for my approval.
Phase 2 — Implement, compare against the exact Riemann solution, and save `sod_shock_tube.png`.</div>

---

# T7: 1D Euler Sod Shock Tube — Result

<div class="img-full">
<img src="../tutorials/07_1d_euler/sod_shock_tube.png">
</div>

<div class="takeaway">
<div class="main">✓ HLL Finite-Volume solver (434 steps, CFL = 0.4) captures all 3 wave families with L₁(ρ) = 7.81×10⁻³.</div>
<div>✓ Same directional operator-splitting pattern scales from 1D Sod tube to 2D/3D astrophysical hydrodynamics.</div>
</div>

---

# Extensive Documentation & Preparing for GitHub

<div class="meta-line"><strong>Workflow:</strong> Code + Verified Outputs + Plots + Git History &nbsp;→&nbsp; <code>README.md</code>, <code>REPORT.md</code> &amp; GitHub-Ready Repo</div>
<div class="verify-line"><strong>Readiness Gate:</strong> Read actual script outputs (never invent numbers), verify relative image links, add <code>.gitignore</code> &amp; dependencies, and review <code>git status</code> before pushing</div>

<div class="prompt-box" style="font-size:16px; padding:14px 18px; line-height:1.42;">
<div class="prompt-label">AI PROMPT (DOCUMENTATION + GITHUB PREP)</div>Document this project and prepare it for GitHub.
Phase 1 — Plan first: Inspect all files, outputs, and plots; propose a plan for `README.md`, `REPORT.md`, `.gitignore`, and `requirements.txt`. Wait for my approval.
Phase 2 — Write the docs from real outputs, verify links, and prepare a clean commit ready to push.</div>

---

# Summary & Key Takeaways

- **1. From Syntax Writer to Physics Director:** Vibe coding lets computational scientists focus on equations, algorithms, and physical insight while AI handles boilerplate.
- **2. Verification is Non-Negotiable:** Never trust code just because it compiles — enforce checksums, Parseval's theorem, conservation laws, Roofline bounds, and exact limits.
- **3. Match Model & Tool to the Task:** Use frontier cloud models for hard architecture, fast/routed tiers (`Gemini Hydrogen` / `Gemini Neon`) for daily work, and CLI (`claude`, `codex`, `agy`, `opencode`), Desktop Apps, or IDEs.
- **4. Safeguard, Document & Share:** Commit checkpoints on **Git/GitHub** and document your work in Markdown (`REPORT.md`).

<div class="callout" style="font-size:17px; line-height:1.45;">
All tutorials, prompts &amp; slides: <code>git clone https://github.com/jskim-kasi/vibecoding-kscse-2026.git</code><br>
GitHub: https://github.com/jskim-kasi/vibecoding-kscse-2026 &nbsp;&nbsp;|&nbsp;&nbsp; Contact: Dr. Jongsoo Kim (jskim@kasi.re.kr)
</div>
