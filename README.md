# Intent Agent Starter Kit

A complete 21-agent orchestration layer for [Augment Intent](https://www.augmentcode.com/). Install a team of specialized AI agents — architect, QA, security, performance, and more — that work together under a Coordinator to ship higher-quality code.

## What You Get

- **Coordinator Override** — Routes tasks to the right specialist, runs verification gates, enforces plan-only mode for analysis requests
- **Developer Override** — Git workflow enforcement, conventional commits, MCP tool integration
- **21 Custom Specialists** — Each with deep domain expertise, structured output formats, and MCP tool instructions

## Quick Start (Claude Code Skill)

The fastest way to install — a Claude Code skill that interviews you about your project and configures everything automatically.

```bash
# 1. Copy the skill to your project
mkdir -p .claude/skills
cp intent-agent-starter-kit/.claude/skills/intent-agent-setup.md .claude/skills/

# 2. In Claude Code, run:
/intent-agent-setup
# or just say: "Set up my Intent agents"
```

The skill will:
1. Detect your Intent installation
2. Ask about your tech stack, MCPs, and workflow
3. Select the right agents for your project
4. Install and configure everything
5. Verify the installation

## Quick Start (Manual)

See [MANUAL-INSTALL.md](MANUAL-INSTALL.md) for step-by-step paste-it-yourself instructions.

## Quick Start (Python Script)

```bash
python3 scripts/install.py
```

## Agent Roster

### Always Installed (Core Team)

| Agent | Role |
|-------|------|
| **Coordinator** | Routes tasks, runs verification gates, manages delegation |
| **Developer** | Git workflow, code implementation, conventional commits |
| **Lead Architect** | System design, ADRs, technology evaluation, Mermaid diagrams |
| **Product Owner** | PRDs, feature breakdown, user stories, prioritization |
| **QA Engineer** | Test suite execution, coverage verification, Gate 3 |
| **Research Analyst** | Technology research, competitive analysis, enrichment pipeline |
| **Devil's Advocate** | Risk review, assumption challenging, confidence scoring, Gate 1 |
| **Security Specialist** | OWASP audits, dependency scanning, threat modeling, Gate 2 |
| **Code Auditor** | Spec-vs-implementation comparison, gap analysis, Gate 2 |
| **Code Simplifier** | Complexity reduction, dead code removal, readability improvement |

### Conditional (Selected Based on Your Project)

| Agent | When Installed | Role |
|-------|---------------|------|
| **Performance Engineer** | Web, Mobile, iOS | Cross-platform optimization, Core Web Vitals, profiling |
| **Design Systems Specialist** | Web | Design tokens, component libraries, WCAG compliance |
| **UI Validator** | Web, Mobile | Visual regression testing, viewport validation, Gate 4 |
| **Mobile Developer** | React Native/Expo | RN optimization, FlashList, Reanimated, Hermes |
| **iOS Developer** | iOS/Swift | SwiftUI patterns, Xcode tooling, Swift concurrency |
| **AI Agent Architect** | AI/ML projects | LangGraph, agent design, LLM integration patterns |
| **Rust Systems Developer** | Rust projects | Ownership patterns, async runtime, unsafe auditing |
| **UX Strategist** | All (optional) | User research, interaction design, conversion optimization |
| **Technical Writer** | Docs-heavy projects | API docs, guides, technical content |
| **DevOps Engineer** | Team projects | CI/CD, deployment, infrastructure as code |
| **Content Strategist** | Team projects | Content planning, editorial workflow |
| **Community Manager** | Community projects | Discord/Telegram management, engagement strategy |
| **Venture Strategist** | Business projects | Market sizing, competitive analysis, pricing strategy |

## Verification Gates

The Coordinator enforces a 4-gate verification pipeline after every implementation wave:

```
Gate 1: Devil's Advocate → Risk Review (10/10 confidence required)
Gate 2: Code Auditor + Security → Coverage & Security Audit (100% coverage)
Gate 3: QA Engineer → Test Suite (zero failures, zero skipped)
Gate 4: UI Validator → Visual Validation (100% pass across viewports)
```

All gates must pass before delivery. No exceptions.

## MCP Integration

The agents are designed to work with these MCP servers (all optional):

| MCP | Used By | Purpose |
|-----|---------|---------|
| **Augment Context Engine** | All agents | Codebase exploration, dependency tracing |
| **EXA** | Research, Security, Performance | Semantic web search, documentation lookup |
| **Firecrawl** | Research, UX, Design Systems | URL scraping, competitor analysis |
| **Greptile** | Code Auditor, Security | Codebase-wide pattern search, PR reviews |
| **Supabase** | Developer, QA, DevOps | Database operations, schema verification |
| **Sequential Thinking** | AI Agent Architect | Multi-step reasoning, state machine design |
| **Context7** | All agents | Library documentation lookup |

Agents only reference MCPs you actually have installed — the skill configures this automatically.

## Prerequisites

- [Augment Intent](https://www.augmentcode.com/) installed
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) (for skill-based installation)
- macOS, Linux, or Windows

## File Structure

```
intent-agent-starter-kit/
├── README.md                          # This file
├── MANUAL-INSTALL.md                  # Step-by-step manual installation
├── .claude/skills/
│   └── intent-agent-setup.md          # Claude Code skill (auto-installer)
├── templates/
│   ├── all-agents-prompt.md           # Universal agent protocol
│   ├── coordinator-override.md        # Coordinator system prompt
│   ├── developer-override.md          # Developer system prompt
│   └── specialists/                   # 21 specialist prompts
│       ├── lead-architect.md
│       ├── product-owner.md
│       ├── qa-engineer.md
│       └── ... (18 more)
└── scripts/
    └── install.py                     # Python CLI installer (backup)
```

## Known Issues

- **Context Engine toggle resets**: The "Use Context Engine" toggle in Intent's Settings sometimes resets after restart. This is an Electron app bug (state stored in LevelDB, not config files). No workaround — report to Augment team if encountered.

## Contributing

Issues and PRs welcome. If you've built a specialist agent that others would find useful, open a PR to add it to `templates/specialists/`.

## License

MIT
