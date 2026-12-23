<div align="center">

<img src="./assets/hero-matrix.svg" alt="StaiLee — Offensive Security Expert & AI Research and Development Engineer" width="100%"/>

<br/>

<img src="https://img.shields.io/badge/Offensive_Security-FF1F3D?style=flat-square&logoColor=white" alt="Offensive Security"/>
<img src="https://img.shields.io/badge/AI_Research_%26_Development-FF1F3D?style=flat-square&logoColor=white" alt="AI Research &amp; Development"/>
<img src="https://img.shields.io/badge/Red_%26_Blue_Automation-FF1F3D?style=flat-square&logoColor=white" alt="Red &amp; Blue Automation"/>
<img src="https://img.shields.io/badge/MCP_%26_Agent_Harnesses-FF1F3D?style=flat-square&logoColor=white" alt="MCP &amp; Agent Harnesses"/>
<img src="https://img.shields.io/badge/Self--Hosted_AI_Infrastructure-FF1F3D?style=flat-square&logoColor=white" alt="Self-Hosted AI Infrastructure"/>

<br/><br/>

**Offensive Security Expert & AI Research & Development Engineer**<br/>
<sub>Autonomous harnesses · bespoke offensive & defensive tooling · full-AI infrastructure</sub>

<br/>

<a href="#-how-i-work">Philosophy</a> ·
<a href="#capability-matrix">Capability Matrix</a> ·
<a href="#flagship-rd">Flagship R&D</a> ·
<a href="#public-builds">Public Builds</a> ·
<a href="#stack">Stack</a> ·
<a href="#contact">Contact</a>

</div>

---

> **Engineered systems, not prompt wrappers.**<br/>
> I build autonomous systems from first principles: agentic harnesses with hard constraints and reproducible evidence, AI R&D loops, bespoke cyber tools designed for a specific operational need, and the self-hosted AI infrastructure they run on.

<a id="-how-i-work"></a>
## 🧠 How I Work — Deep Engineering, Not Prompt Wrappers

There is a difference between calling a chat model in a loop and **engineering an AI system** that survives contact with reality. My work sits at the intersection of **expert offensive security** and **hands-on AI research and development**:

- **AI R&D from first principles** — designing agent architectures, deterministic tool interfaces, evaluation and guardrail loops, model routing, fine-tuning audits, and prompt-injection / LLM red-teaming research. Models are components inside a controlled system, never a substitute for engineering.
- **Red team AND blue team automation** — I work both sides of the board: autonomous offensive killchains and exploit-validation harnesses on one side; detection, evidence and SOC reporting pipelines on the other. Knowing how an attack actually lands is what makes defense automation work — and vice versa.
- **Bespoke tools for real problems** — when an off-the-shelf tool stops at the problem, I write the tool that solves it: custom scanners, protocol and Wi-Fi workflows, reverse-engineering pipelines, OSINT engines, voice-to-LLM pipelines and specialized MCP servers built around a precise operational requirement.
- **Full-AI infrastructure I own and run** — local model inference, speech-to-text and text-to-speech stacks, LLM gateways and proxy rotation, 24/7 agent runtimes and multi-host orchestration across my own machines (Tailscale, systemd, Python/Go services, GPU compute).

---

<a id="capability-matrix"></a>
## 🗺️ Capability Matrix

<div align="center">
  <img src="./assets/systems-map.svg" alt="Four engineering pillars: AI R&D, Red & Blue automation, bespoke tooling, full-AI infrastructure" width="100%"/>
</div>

| Pillar | What I actually build | Concrete examples from my work |
|:---|:---|:---|
| **AI Research & Development** | Agent harnesses with strict state machines, deterministic tool schemas, sandboxed execution, hard circuit breakers, evaluation & audit loops | Custom multi-agent pentest and RE harnesses, LLM security & prompt-injection research, fine-tuning data/audit pipelines |
| **Red & Blue Automation** | Autonomous offensive workflows with proof gates; automated classification, triage and client-ready defensive reporting | Multi-phase pentest killchains with reproducible proof checks; deterministic firewall/IPS log-to-report and detection pipelines |
| **Bespoke Tool Engineering** | Single-purpose cyber tools engineered for one exact need — no generic wrappers | Wi-Fi pentest workflow, OSINT entity-graph engine (22 collectors), CPU emulation MCP for shellcode analysis, network scanners and recon engines |
| **Full-AI Infrastructure** | Local model serving, speech pipelines, LLM gateways & proxy rotation, multi-host 24/7 runtimes | Local `Whisper → Qwen (llama.cpp) → Piper` voice pipeline over SIP/Asterisk, self-hosted LLM proxy routing, Tailscale-isolated compute nodes |

---

<a id="flagship-rd"></a>
## ⚔️ Flagship R&D — Built in the Vault

> **Note on links:** my core systems and R&D are developed in **private repositories**. Below are their real names, roles and audited engineering metrics — deliberately shown **without links** rather than sending visitors to 404 pages.

| System | Domain | What it is & engineering facts | Access |
|:---|:---|:---|:---|
| **Typhon** | Agentic pentest harness | Autonomous black-box offensive harness built around a **`Φ0 → Φ8` killchain**, **150 skills** across 8 domains, **7 specialized sub-agents**, an **Atlas probe engine** (audited at **59 probe classes**) and a reproducible **ZFP evidence** discipline (facts observed vs. interpretation, proof or it didn't happen). | `PRIVATE R&D` |
| **Harpé** | Reverse engineering blade | Typhon's reverse-engineering workflow: tiered routing (**`triage` / `deep` / `dynamic`**), static and dynamic analysis modules (Ghidra, angr, binary triage), strict handoff contracts and verified JSONL findings handed back to Typhon. | `PRIVATE R&D` |
| **Cassandre** | Autonomous intelligence & MCP | 24/7 read-only open-source intelligence pipeline (**173 seed profiles**, **76 multilingual EN/ZH/JA/FR searches** biased toward small-account `Live` drops), Camoufox capture, **SQLite FTS5** corpus, deterministic 0-cost scoring, and a **read-only MCP server** so agents can query the corpus directly. | `PRIVATE R&D` |
| **Kéraunos** | Wireless security workflow | Authorized Wi-Fi pentest workflow integrated with Typhon's arsenal: recon, handshake capture, scoped attack ladders and strict operational guardrails. | `PRIVATE R&D` |
| **Helios** | OSINT & surface engine | Bespoke OSINT and entity-graph engine: **22 collectors** (18 passive, 4 active), confidence-fused entity graph, secrets/vault module (Fernet / scrypt) and interactive graph cockpit. | `PRIVATE R&D` |
| **LocalIA / Voice AI** | Full-AI voice infrastructure | End-to-end self-hosted voice-to-LLM pipeline bridging telephony and local models: **SIP / Asterisk → Whisper STT → Qwen local LLM → Piper TTS** served on dedicated GPU compute with FastAPI orchestration. | `PRIVATE R&D` |
| **SOC / Blue Automation** | Defensive pipelines | Deterministic log-to-report automation for firewall/IDS exports (IPS classification, structured client reporting, triage pipelines) built alongside the offensive harnesses. | `PRIVATE R&D` |

---

<a id="public-builds"></a>
## 🧪 Selected Public Builds

*A storefront slice — public tools and engineering experiments. They are a window into how I code, while the core harnesses above are built in the Vault.*

| Repository | Stack | What it is |
|:---|:---|:---|
| **[Argos](https://github.com/StaiLee/Argos)** | Go | Concurrent network scanner design with war-room TUI concepts and recon modules |
| **[Ikelos](https://github.com/StaiLee/Ikelos)** | Go · Bubble Tea | Tactical website cloner & web-recon engine with a terminal UI |
| **[Orion](https://github.com/StaiLee/Orion)** | JavaScript | Interactive 3D SOC / cyber-telemetry visualization concept |
| **[GolangPScan](https://github.com/StaiLee/GolangPScan)** | Go | Lightweight concurrent TCP port scanner |
| **[Emu8](https://github.com/StaiLee/Emu8)** | Go · Ebiten | CHIP-8 emulator with graphical output |
| **[KRID](https://github.com/StaiLee/KRID)** | Go · SQLite | Full-stack forum (auth, posts, likes, rate limiting) |

---

<a id="stack"></a>
## 🧰 Stack & Tooling

| Area | Tools & technologies I work with |
|:---|:---|
| **Offensive & RE** | Kali Linux, Burp Suite, Nmap, Wireshark, Ghidra, IDA, angr, Frida, hashcat, custom Python/Go offensive tooling, EASM & proof-based pentest workflows |
| **AI Engineering** | Agentic harness design, MCP servers/clients, structured tool calling, deterministic guardrails, local inference (`llama.cpp`, Ollama, Qwen/DeepSeek-class models), Whisper & Piper speech stacks, prompt-injection / AI red teaming |
| **Languages** | **Python** and **Go** as core engineering languages, **TypeScript / JavaScript / Node.js** for tooling & web interfaces, plus Rust/C# and shell scripting when the target requires it |
| **Infrastructure** | Linux, systemd, Docker, Tailscale, multi-host self-hosted compute (GPU server, home server, VPS), SQLite (FTS5), CI & release automation |

---

<a id="contact"></a>
## 📡 Telemetry & Contact

- **Live host telemetry:** this repository keeps a daily machine snapshot under [`journal/latest.json`](journal/latest.json) (compute host load/disk, workstation availability, server health — pushed automatically).
- **Offensive security & engagements:** **[staili.fr](https://staili.fr)** — web pentest and external EASM work.

<div align="center">
<br/>
<sub><b>STAILEE</b> · Offensive Security × AI R&D · <code>Engineered systems, not prompt wrappers.</code></sub>
</div>
