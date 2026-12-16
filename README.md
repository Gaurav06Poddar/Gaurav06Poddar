<div align="center">
  <a href="https://gaurav06poddar.github.io">
    <img src="./assets/hero-3d-constellation.svg" alt="Gaurav Poddar — Launch Interactive 3D Portfolio" width="100%" />
  </a>
</div>

<p align="center">
  <a href="https://gaurav06poddar.github.io"><strong>🌐 Interactive 3D Site</strong></a> •
  <a href="https://gaurav06poddar.github.io/latent-lens/"><strong>🔬 LatentLens</strong></a> •
  <a href="https://gaurav06poddar.github.io/swarm-arena/"><strong>🕸️ SwarmArena</strong></a> •
  <a href="https://gaurav06poddar.github.io/kernel-scope/"><strong>⚡ KernelScope</strong></a> •
  <a href="https://gaurav06poddar.github.io/eval-forge/"><strong>📐 EvalForge</strong></a> •
  <a href="https://www.linkedin.com/in/gauravpoddar-gp13/"><strong>LinkedIn</strong></a>
</p>

---

### Interactive AI & ML Visualizers (Live Animated Previews)

<table>
  <tr>
    <td width="50%" align="center">
      <a href="https://gaurav06poddar.github.io/latent-lens/">
        <img src="./assets/attention-flow.svg" alt="LatentLens Multi-Head Attention, KV-Cache and MoE Visualizer" width="100%" />
      </a>
      <br />
      <strong><a href="https://github.com/Gaurav06Poddar/latent-lens">LatentLens</a></strong> • Multi-Head Attention, Paged KV &amp; MoE (<a href="https://gaurav06poddar.github.io/latent-lens/">Live Demo</a>)
    </td>
    <td width="50%" align="center">
      <a href="https://gaurav06poddar.github.io/swarm-arena/">
        <img src="./assets/swarm-arena-live.svg" alt="SwarmArena Multi-Agent Verification Mesh" width="100%" />
      </a>
      <br />
      <strong><a href="https://github.com/Gaurav06Poddar/swarm-arena">SwarmArena</a></strong> • Adversarial Multi-Agent Mesh (<a href="https://gaurav06poddar.github.io/swarm-arena/">Live Demo</a>)
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="https://gaurav06poddar.github.io/kernel-scope/">
        <img src="./assets/roofline-telemetry.svg" alt="KernelScope GPU Roofline and Tile Profiler" width="100%" />
      </a>
      <br />
      <strong><a href="https://github.com/Gaurav06Poddar/kernel-scope">KernelScope</a></strong> • GPU Roofline &amp; Tensor-Core Tile Profiler (<a href="https://gaurav06poddar.github.io/kernel-scope/">Live Demo</a>)
    </td>
    <td width="50%" align="center">
      <a href="https://gaurav06poddar.github.io/eval-forge/">
        <img src="./assets/calibration-curve.svg" alt="EvalForge LLM Calibration and Temperature Scaling" width="100%" />
      </a>
      <br />
      <strong><a href="https://github.com/Gaurav06Poddar/eval-forge">EvalForge</a></strong> • LLM Calibration &amp; Temperature Scaling (<a href="https://gaurav06poddar.github.io/eval-forge/">Live Demo</a>)
    </td>
  </tr>
</table>

---

### Frontier AI Open-Source Impact (117+ PRs)

<div align="center">
  <img src="./assets/oss-impact-matrix.svg" alt="Open-Source AI Engineering Impact Matrix" width="100%" />
</div>

| Organization / Repo | Focus Area | Highlighted Contributions |
| :--- | :--- | :--- |
| **NVIDIA / TensorRT-LLM** | LLM Inference &amp; Eval | MMLU per-instance RNG &amp; budget balance (`#24031` &amp; `#24032` approved), GPQA cache key (`#24033` approved), `ClusterStorage.get` typing (`#24105`), PP V1 pause handling (`#24106`) |
| **NVIDIA / Megatron-LM** | Distributed Training | Native optimizer resume (`#10641`), FP8/dist-checkpoint deadlock (`#10642`), Gemma4 CP mask (`#10643`), mixed-dtype grad norm (`#10645`), full-validation broadcast (`#10646`) |
| **Google / ADK, GenAI, Gemma, Gemini CLI** | Agent SDKs &amp; Tooling | Curated chat history &amp; AFC rollback (`python-genai#3532`, `#3534`), async loop cleanup (`#3533`), ADK eval &amp; session state (`#8630`–`#8638`), Gemini CLI security &amp; MCP |
| **Meta / PyTorch, TorchTitan, TorchRL** | RL &amp; Parallelism | CISPO/GRPO detached IS weights (`rl#4862`), SFT reference masking (`rl#4863`), TorchTitan AuxLoss &amp; pipeline parallelism |
| **Confident AI / DeepEval** | LLM Red-Teaming | Centralized `BaseVulnerability.is_vulnerable()` across 40 subclasses ([`deepeval#3857` Merged](https://github.com/confident-ai/deepeval/pull/3857)) + 7 open fixes (`#4069`–`#4075`) |
| **Oumi** | Safe Checkpoints | Enforced `weights_only=True` checkpoint loading ([`oumi#2781` Merged](https://github.com/oumi-ai/oumi/pull/2781)) |
| **Microsoft &amp; Apple** | 1-bit &amp; Edge AI | BitNet GGUF pooling (`BitNet#695`), MarkItDown DOCX headers (`#3049`), MLX Whisper &amp; CoreMLTools op decomposition |
| **ScalingIntelligence / EleutherAI / EvalPlus** | GPU &amp; Eval Security | KernelBench static checker (`#187`), `math_grader` AST hardening (`lm-eval#4710`), `unsafe_execute` sandboxing (`evalplus#341`) |

---

### AI Systems &amp; Engineering Architecture

<div align="center">
  <img src="./assets/ai-architecture-orbit.svg" alt="AI Engineering Architecture Pillars" width="100%" />
</div>

| System | Domain | Core Engineering | Repository |
| :--- | :--- | :--- | :--- |
| **LatentLens** | Interpretability &amp; Viz | Multi-head attention, paged KV-cache blocks, Top-2 MoE routing, live prompt Canvas explorer | [`Gaurav06Poddar/latent-lens`](https://github.com/Gaurav06Poddar/latent-lens) |
| **SwarmArena** | Multi-Agent Verification | Multi-scenario Planner/Scout/Coder/Critic/Verifier topology, token budgets, interactive sim | [`Gaurav06Poddar/swarm-arena`](https://github.com/Gaurav06Poddar/swarm-arena) |
| **KernelScope** | GPU Kernel Profiling | Roofline modeling (`H100`/`B200`/`A100`/`4090`), 3-stage SMEM occupancy, CTA tile sweep | [`Gaurav06Poddar/kernel-scope`](https://github.com/Gaurav06Poddar/kernel-scope) |
| **EvalForge** | LLM Calibration &amp; Eval | ECE, MCE, Brier, NLL, AUROC, and NLL-optimal Temperature Scaling (`T*`) | [`Gaurav06Poddar/eval-forge`](https://github.com/Gaurav06Poddar/eval-forge) |
| **NexusRAG** | Hybrid Agentic RAG | BM25+ &amp; dense RRF fusion, MMR reranking, multi-hop decomposition, citation verification | [`Gaurav06Poddar/nexus-rag`](https://github.com/Gaurav06Poddar/nexus-rag) |
| **FlowForge Agents** | Multi-Agent DAGs | Kahn topological waves, `@tool` JSON Schema validation, SQLite HITL pause/resume checkpoints | [`Gaurav06Poddar/flowforge-agents`](https://github.com/Gaurav06Poddar/flowforge-agents) |
| **SynthStream Studio** | Multimodal Generation | Timed storyboards, `1280x720` SVG motion frames, AST-verified code cards, critic gates | [`Gaurav06Poddar/synthstream-studio`](https://github.com/Gaurav06Poddar/synthstream-studio) |
| **neXaQuant** | FinTech Multi-Agent | HackNYU 2025 AI trading intelligence: NL strategy parsing, multi-model routing &amp; backtesting | [`Gaurav06Poddar/neXaQuant`](https://github.com/Gaurav06Poddar/neXaQuant) |
| **Options Pricing Suite** | Quant Finance | Black-Scholes Greeks, Binomial &amp; Monte Carlo pricing, IV surfaces, Heston &amp; Carr-Madan FFT | [`Gaurav06Poddar/options-pricing-suite-gaurav-poddar`](https://github.com/Gaurav06Poddar/options-pricing-suite-gaurav-poddar) |
| **KernelAgent** | GPU Kernel Agents | Autonomous GPU kernel generation and optimization workflows via deep agents | [`Gaurav06Poddar/KernelAgent`](https://github.com/Gaurav06Poddar/KernelAgent) |

---

### Live Profile Telemetry

<div align="center">
  <img src="./assets/live-pulse.svg" alt="GitHub Live Telemetry" width="100%" />
</div>
