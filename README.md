<div align="center">
  <h1>Intent Agent Starter Kit</h1>
  <p><b>A ready-made AI software team for your coding agent.</b><br>
  One coordinator plans the work, 22 specialists do it, and four checks must pass before anything ships.</p>

  <p>
    <img src="https://img.shields.io/badge/specialists-22-3ECF8E?style=flat-square" />
    <img src="https://img.shields.io/badge/quality_checks-4-3ECF8E?style=flat-square" />
    <img src="https://img.shields.io/badge/license-MIT-black?style=flat-square" />
  </p>
</div>

---

## What it is

A set of tested prompts that turn one AI coding agent into a small team. Built for [Augment Intent](https://www.augmentcode.com/), and usable in any agent that reads skill files (Claude Code, ChatGPT/Codex, Cursor or another model).

- **Coordinator:** reads the task, makes a plan, and sends each part to the right specialist.
- **Developer:** writes the code, uses Git properly, and keeps commits clean.
- **22 specialists:** architecture, security, testing, design, performance, mobile, Rust, product, research, writing and more.

## How a task flows

```mermaid
graph TD
    You((You)) --> Coordinator[Coordinator: plans]
    Coordinator --> Dev[Developer: builds]
    Dev --> Arch[Architect]
    Dev --> Sec[Security]
    Dev --> QA[QA]
    Dev --> UX[UX]
    Arch --> G1{1. Risk review}
    Sec --> G2{2. Security audit}
    QA --> G3{3. Tests}
    UX --> G4{4. Visual check}
    G4 --> Ship((Ship))
```

## The 4 checks

| Check | What it asks |
| :--- | :--- |
| 1. Risk review | What could break? A "devil's advocate" must be confident before work starts. |
| 2. Security audit | Are there holes an attacker could use? |
| 3. Tests | Do all tests pass, and is the new code covered? |
| 4. Visual check | Does the screen look and behave as designed? |

If a check fails, the work goes back to the right specialist to fix.

## Setup

### Option 1: skill file (recommended)

```bash
mkdir -p .claude/skills
git clone https://github.com/Jeshrum/intent-agent-substrate
cp intent-agent-substrate/.claude/skills/intent-agent-setup.md .claude/skills/
```

Then run `/intent-agent-setup` in your coding agent. It asks a few questions and sets up your team.

### Option 2: installer

```bash
python3 scripts/install.py
```

Adds the coordinator and specialists to your Augment Intent settings.

More detail: [MANUAL-INSTALL.md](MANUAL-INSTALL.md) · [How the agents work together](docs/AGENT-ORCHESTRATION.md) · [The 4 checks](docs/VERIFICATION-PIPELINE.md)

## Core specialists

| Specialist | Job |
| :--- | :--- |
| Lead Architect | System design, decision records, diagrams |
| Devil's Advocate | Risk review (check 1) |
| Security Specialist | Security audit and threat modelling (check 2) |
| QA Engineer | Runs tests and checks coverage (check 3) |
| UI Validator | Visual check (check 4) |
| Code Auditor | Finds gaps between the spec and the code |
| Venture Strategist | Market size, pricing, growth |

All 22 are in [`templates/specialists`](templates/specialists).

## What I added (v2)

- **Venture Architect**, a new specialist for early product strategy
- Clearer docs and a diagram of the full flow
- A friendlier installer with coloured output

## License

MIT. Based on the original Intent Agent Starter Kit by Dallion King. See [LICENSE](LICENSE).
