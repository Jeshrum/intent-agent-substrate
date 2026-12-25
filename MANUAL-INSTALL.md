# Manual Installation Guide

Step-by-step instructions for installing the Intent Agent Starter Kit by hand, without an AI coding agent.

## Prerequisites

- [Augment Intent](https://www.augmentcode.com/) installed and running
- A text editor with JSON support (VS Code, Sublime, etc.)
- This repository cloned or downloaded locally

## Locate Your Config Files

Intent stores configuration in these locations:

| OS | Path |
|----|------|
| **macOS** | `~/Library/Application Support/intent/settings.json` |
| **Linux** | `~/.config/intent/settings.json` |
| **Windows** | `%APPDATA%/intent/settings.json` |

The workspace config is stored as `workspace-config.json` in the same directory. You will only need `settings.json` for this installation.

---

## Step 1: Install the Universal Agent Protocol

This protocol applies to every agent in the system and ensures consistent behavior.

1. Open Intent
2. Go to **Settings > Agents**
3. Find the **"All agents"** system prompt field
4. Open `templates/all-agents-prompt.md` from this repo in your text editor
5. Copy everything below the `---` separator and paste it into the "All agents" field
6. Click **Save**

---

## Step 2: Configure the Coordinator Override

The Coordinator (called "spec-writer" internally) gains structured planning, MCP delegation, and verification gates.

1. In **Settings > Agents**, click the **Coordinator** (spec-writer) agent
2. Click **"Edit System Prompt"**
3. Open `templates/coordinator-override.md` from this repo
4. Copy everything below the `---` separator
5. Paste it **after** the existing system prompt (do not replace it)
6. Click **Save**

---

## Step 3: Configure the Developer Override

The Developer agent gains git workflow enforcement, conventional commits, and MCP tool integration.

1. In **Settings > Agents**, click the **Developer** agent
2. Click **"Edit System Prompt"**
3. Open `templates/developer-override.md` from this repo
4. Copy everything below the `---` separator
5. Paste it **after** the existing system prompt (do not replace it)
6. Click **Save**

---

## Step 4: Add Custom Specialists

For each specialist you want to add, repeat this process:

1. Open **Settings > Agents > "Create Specialist"**
2. Set the **Name** (from the template file header)
3. Set the **Description** (from the template file header)
4. Paste the prompt content into the **System Prompt** field
5. Set **Model** to `claude-code:default`
6. Click **Save**

### Core Specialists (Recommended for All Projects)

| # | Template File | Name | Description |
|---|---------------|------|-------------|
| 1 | `specialists/lead-architect.md` | Lead Architect | System design, ADRs, technology evaluation, Mermaid diagrams |
| 2 | `specialists/product-owner.md` | Product Owner | PRDs, feature breakdown, user stories, prioritization |
| 3 | `specialists/qa-engineer.md` | QA Engineer | Test suite execution, coverage verification, Gate 3 |
| 4 | `specialists/research-analyst.md` | Research Analyst | Technology research, competitive analysis, enrichment pipeline |
| 5 | `specialists/devils-advocate.md` | Devil's Advocate | Risk review, assumption challenging, confidence scoring, Gate 1 |
| 6 | `specialists/security-specialist.md` | Security Specialist | OWASP audits, dependency scanning, threat modeling, Gate 2 |
| 7 | `specialists/code-auditor.md` | Code Auditor | Spec-vs-implementation comparison, gap analysis, Gate 2 |
| 8 | `specialists/code-simplifier.md` | Code Simplifier | Complexity reduction, dead code removal, readability |

### Conditional Specialists (Select Based on Your Project)

| # | Template File | Name | Install When |
|---|---------------|------|-------------|
| 9 | `specialists/performance-engineer.md` | Performance Engineer | Web, mobile, or iOS projects |
| 10 | `specialists/design-systems-specialist.md` | Design Systems Specialist | Web projects with component libraries |
| 11 | `specialists/ui-validator.md` | UI Validator | Web or mobile projects (Gate 4) |
| 12 | `specialists/mobile-developer.md` | Mobile Developer | React Native / Expo projects |
| 13 | `specialists/ios-developer.md` | iOS Developer | Swift / SwiftUI projects |
| 14 | `specialists/ai-agent-architect.md` | AI Agent Architect | AI/ML or agent-based projects |
| 15 | `specialists/rust-systems-developer.md` | Rust Systems Developer | Rust projects |
| 16 | `specialists/ux-strategist.md` | UX Strategist | Any project needing user research |
| 17 | `specialists/technical-writer.md` | Technical Writer | Documentation-heavy projects |
| 18 | `specialists/devops-engineer.md` | DevOps Engineer | Team projects with CI/CD needs |
| 19 | `specialists/content-strategist.md` | Content Strategist | Content planning, editorial workflow |
| 20 | `specialists/community-manager.md` | Community Manager | Discord/Telegram community projects |
| 21 | `specialists/venture-strategist.md` | Venture Strategist | Business planning, market analysis |

---

## Step 5: Verify Installation

1. **Restart Intent** completely (quit and reopen)
2. Open **Settings > Agents**
3. Verify all installed agents appear in the list
4. Start a new workspace and give it a task (e.g., "Analyze the architecture of this project")
5. Confirm the Coordinator delegates to the appropriate specialist(s)

---

## Editing settings.json Directly (Advanced)

If you prefer editing the config file directly instead of using the UI, close Intent first, then open `settings.json`.

### JSON Structure

**Behavior prompt overrides** (for Coordinator and Developer):

```json
{
  "behaviorPromptOverrides": {
    "spec-writer": "Your coordinator override content here...",
    "developer": "Your developer override content here..."
  }
}
```

**Custom specialists** (array of agent definitions):

```json
{
  "custom-specialists": [
    {
      "id": "custom-lead-architect-1709337600000",
      "name": "Lead Architect",
      "description": "System design, ADRs, technology evaluation",
      "model": "claude-code:default",
      "behaviorPrompt": "Your specialist prompt content here..."
    }
  ]
}
```

### ID Format

Each specialist needs a unique ID: `custom-{name}-{timestamp}`

- Use lowercase, hyphenated name (e.g., `lead-architect`, `qa-engineer`)
- Timestamp is milliseconds since epoch (e.g., `Date.now()` in a browser console)

### Model

Set this to the model you use. The default value is `"claude-code:default"`; any model Intent supports works.

> **WARNING**: Back up `settings.json` before editing. Invalid JSON will prevent Intent from starting. Use a JSON validator (e.g., `python3 -m json.tool settings.json`) to check your edits before saving.

---

## MCP Setup (Optional)

If you use MCP servers, configure them in Intent's settings. The agents include tool-usage instructions for the following MCPs:

| MCP | Setup | Used For |
|-----|-------|----------|
| **Augment Context Engine** | Built into Intent (toggle in Settings) | Codebase exploration, dependency tracing |
| **EXA** | Add EXA MCP config with your API key | Semantic web search, documentation lookup |
| **Firecrawl** | Add Firecrawl MCP config with your API key | URL scraping, competitor analysis |
| **Greptile** | Add Greptile MCP config with your API key | Codebase-wide pattern search, PR reviews |
| **Supabase** | Add Supabase MCP config with project ref and key | Database operations, schema verification |
| **Sequential Thinking** | Add Sequential Thinking MCP config (no API key needed) | Multi-step reasoning, state machine design |
| **Context7** | Add Context7 MCP config (no API key needed) | Library documentation lookup |

Add MCP configurations in **Settings > MCP** within Intent. Each MCP server requires its own entry with the appropriate transport type and credentials.

---

## Troubleshooting

**Agents not appearing after installation**
- Restart Intent completely (quit and reopen, not just reload)
- If you edited `settings.json` directly, validate the JSON: `python3 -m json.tool settings.json`
- Check that each specialist has a unique `id` value

**Context Engine toggle resets after restart**
- This is a known Electron app bug — the toggle state is stored in LevelDB, not in config files
- There is no workaround; report to the Augment team if encountered
- The toggle reset does not affect agent functionality once re-enabled

**Settings not saving via the UI**
- Check file permissions on `settings.json`
- If editing the file directly, ensure Intent is fully closed first (the app overwrites the file on exit)
- On macOS, check that the `Application Support/intent/` directory is not read-only

**Coordinator not delegating to specialists**
- Verify the Coordinator override was appended (not replaced) in the system prompt
- Check that the specialist names in your installation match the routing table in the Coordinator override
- Restart Intent and try again with a fresh workspace
