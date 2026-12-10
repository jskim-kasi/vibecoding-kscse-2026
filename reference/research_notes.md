# Research Notes: 2026 KSCSE/KISTI Winter School — Vibe Coding Lecture

## 1. Event & Lecture Context
- **Event**: 10th KSCSE / KISTI AI · HPC · Quantum Winter School (2026년 한국계산과학공학회/KISTI AI · HPC · Quantum 겨울학교)
- **Dates**: Dec 14 (Mon) – Dec 16 (Wed), 2026 (2 nights, 3 days)
- **Venue**: Mona Yongpyong Resort, Greenpia Condo Rainbow Hall
- **Audience**: ~80 undergraduate/graduate students and researchers in computational science & engineering
- **Session**: Day 1, Dec 14 (Mon), 13:30–16:30 (3 hours) — Session 1
- **Title**: 과학·공학 문제 해결을 위한 바이브 코딩 (Vibe Coding for Solving Scientific & Engineering Problems)
- **Published Topics**:
  - Vibe coding concepts & AI-native IDE setup
  - Prompt-based auto-generation & verification of fundamental numerical algorithms
  - Matrix multiplication & Roofline plot (arithmetic intensity vs. memory bandwidth)
  - 2D Heat eq., 1D/3D Euler eq., radio telescope spectrometer (`kffxspec`) real-world showcase
- **Official Language**: Korean (spoken), English/Korean (PPT) → User requested **English slides**.

## 2. Speaker Profile (Dr. Jongsoo Kim)
- **Affiliation**: Principal Researcher, Korea Astronomy and Space Science Institute (KASI) (`jskim@kasi.re.kr`)
- **Society Leadership**:
  - **President**, Korean Society for Computational Science and Engineering (KSCSE / 한국계산과학공학회)
  - **Vice President**, Korean Astronomical Society (KAS / 한국천문학회, 2026–present)
- **Education**: B.S. (1988), M.S. (1990), Ph.D. (1998), Dept. of Astronomy, Seoul National University
- **International Experience**:
  - Postdoc, NCSA, University of Illinois (2000–2002)
  - Sponsored Researcher, Cavendish Laboratory, University of Cambridge (2008–2010)
- **Major Research & Honors**:
  - Numerical astrophysics (Jeans/Parker instabilities, ISM turbulence, star formation), ~150 refereed papers
  - Founding member of the Event Horizon Telescope (EHT) collaboration; **2020 Breakthrough Prize** (first image of a black hole)
  - PI of Korean ALMA Project; leading GPU spectrometer development for ALMA Wideband Sensitivity Upgrade (with NAOJ)
  - Board Member (former Chair / Vice Chair) of JCMT & East Asian Observatory (EAO); former Director of Radio Astronomy Division, KASI

## 3. Vibe Coding: Origin & Future Prospects
- **Coined by**: Andrej Karpathy (OpenAI co-founder, former Tesla AI Director) on **February 2, 2025** on X: *"fully give in to the vibes, embrace exponentials, and forget that the code even exists."*
- **Cultural Milestone**: Named **Collins English Dictionary Word of the Year (2025)**.
- **Core Loop**: Natural-language intent → LLM code generation → Execute & observe output/errors → Feed errors/refinements back → Iterate.
- **2025 → 2026 Evolution**: Bifurcation into:
  1. *Casual Vibe Coding* (rapid prototyping, throwaway scripts, non-programmer democratization)
  2. *Agentic Engineering* (Karpathy & industry 2026 framing): rigorous human-in-the-loop orchestration with automated tests, physical/mathematical verification, CI/CD, and security guardrails — essential for computational science & HPC.

## 4. AI Intelligence Index, Speed, Cost & Local AIs (Late 2026)
- **Artificial Analysis Intelligence Index (v5.0)**: Equal 25% weights across Knowledge Work, Coding (FrontierCode 2.0, Terminal-Bench), Science, and General Knowledge (0–100 scale).
- **Frontier Models (Representative Benchmarks, Late 2026)**:
  - **Anthropic Claude Fable 5.2 (Max)**: Intelligence ~64.6–65.0 | \$8 / \$40 per 1M tokens | 1M context
  - **OpenAI GPT-6.2 / GPT-6 Astra (Max)**: Intelligence ~56.9–62.0 | ~\$10 / \$50 per 1M tokens | 1M context
  - **Google Gemini 4 Carbon / Neon**: Intelligence ~60.0–62.0 | \$4 / \$20 per 1M tokens | 1M context (and high-speed Hydrogen/Flash tiers)
  - **Anthropic Claude Opus 5.5 (Max)**: Intelligence ~59.1 | \$4 / \$20 per 1M tokens | 1M context
- **Speed & Cost Dynamics**:
  - *Reasoning Tax*: Hidden thinking tokens increase Time-to-First-Token (20–70s on max effort) and total cost per agentic task (\$1–\$14+ per complex coding task).
  - *Multi-model Routing* (e.g., Copilot Fusion, hybrid fast+deep agents) cuts task cost dramatically by dispatching sub-tasks to lightweight models.
- **Local / Open-Weight AIs (NVIDIA Nemotron, Qwen, DeepSeek, Llama, GLM)**:
  - **NVIDIA Nemotron 3.5 / 4**: Hybrid Mamba-2 + Transformer + LatentMoE architecture with Multi-Token Prediction (MTP) and configurable `enable_thinking`; up to 1M context.
    - *Nemotron-3.5 Lightning/Nano* (~30B total / 3B active): runs on a single 24GB workstation GPU (RTX 3090/4090) for fast local coding loops.
    - *Nemotron-3.5 Super* (~120B / 12B active) & *Nemotron-3 Ultra* (550B / 55B active): enterprise/HPC multi-GPU nodes; TensorRT-LLM / NIM / vLLM / Ollama serving.
  - **Other leading open-weight coding families**: Qwen (Apache 2.0, strong coding & multilingual), DeepSeek (MIT, MoE reasoning), Meta Llama, Z.ai GLM-5.
  - **When to Use Local AIs**: (1) Sensitive/proprietary data (unpublished observatory data, defense/industrial IP), (2) Air-gapped or restricted HPC clusters, (3) High-volume batch automation with zero marginal API cost, (4) Domain-specific fine-tuning & full reproducibility, (5) Offline / low-latency local iteration.

## 5. Vibe Coding Tools Ecosystem (2026)
- **CLI / Terminal Agents**:
  - **Antigravity CLI (`agy`)**: Lightweight terminal TUI for fast agent interaction, subagents, slash commands, skills, MCP.
  - **OpenCode**: Open-source (MIT) model-agnostic TUI agent supporting 200+ providers & local models (Ollama/vLLM), MCP, client/server remote sync.
  - **Claude Code** (Anthropic), **Codex CLI** (OpenAI, OS sandboxing + cloud handoff), **Gemini CLI** (Google, large context).
  - *Why CLIs matter for scientists*: Run directly over `ssh` on HPC login/compute nodes (e.g., KISTI Hangang, observatory GPU servers).
- **Agentic Applications & IDEs**:
  - **Google Antigravity (2.0 / IDE)**: Standalone AI-first desktop app & IDE with parallel multi-agent orchestration, artifacts, browser automation, skills, MCP, and sandboxed terminal execution.
  - **VS Code (+ GitHub Copilot / Cline / Roo Code)**: Standard extensible editor with enterprise stability and multi-model agent extensions.
  - **Cursor & Windsurf**: AI-native VS Code forks with multi-file Composer/Flows and predictive inline edits.

## 6. Real-World Showcase: `kffxspec` (v1.4.0)
- **What**: Real-time multi-stream GPU digital spectrometer for the Korean VLBI Network (KVN), KASI.
- **Architecture**: Two-stage hierarchical FFX Polyphase Filter Bank — Stage 1 Coarse OSPFB (512-br, 2,560-tap Remez FIR, >60 dB stopband) + Stage 2 Fine CSPFB (512-br, 2,560-tap Remez FIR, >75 dB stopband, 0 dB scalloping loss) using CUDA 13.4 + NVIDIA MathDX `cuFFTDx`.
- **Capabilities**:
  - Up to **32.768 Gbps** zero-drop multi-link 10GbE VDIF UDP ingestion (`recvmmsg`, NUMA-pinned)
  - **81,920 fine channels / window** (up to **1,310,720 total channels** across 16 windows) across all 8 OCTAD modes (4096–32 Msps)
  - Full Stokes polarimetry ($I, Q, U, V$), Stage 5 GPU 4-level quantization correction (`--qc`), 560B KVN DSMv3 archiving, full KVN M&C TCP protocol + 33-step automated test suite
  - **Performance**: 4.88× real-time (256-br) / 1.71×–3.33× real-time (512-br + Stage 5 QC) on a single **NVIDIA RTX 3090**.
  - **Codebase**: ~2,125+ lines of core CUDA kernels (`dsp_kernels.cuh`, `dsp_params.cuh`, `qc_engine.cuh`, `main.cu`) plus C++ network/M&C/format modules, 6 in-situ scientific verification problems, and Python plotting tools.
