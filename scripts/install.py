#!/usr/bin/env python3
"""
Intent Agent Starter Kit — Installer

Configures Augment Intent with a multi-agent orchestration system.
Interviews the user about their project, selects appropriate agents,
and writes the configuration to Intent's settings.json.

Usage:
    python3 install.py
    python3 install.py --dry-run
    python3 install.py --templates-dir /path/to/templates
"""

import argparse
import json
import os
import platform
import shutil
import sys
import time
from pathlib import Path


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

# Core agents always installed regardless of project type
CORE_AGENTS = [
    "lead-architect",
    "venture-architect",
    "product-owner",
    "qa-engineer",
    "research-analyst",
    "devils-advocate",
    "security-specialist",
    "code-auditor",
    "code-simplifier",
]

# Conditional agents mapped to the triggers that activate them
CONDITIONAL_AGENTS = {
    "performance-engineer": ["web", "mobile-rn", "ios"],
    "design-systems-specialist": ["web"],
    "ui-validator": ["web", "mobile-rn"],
    "mobile-developer": ["mobile-rn"],
    "ios-developer": ["ios"],
    "ai-agent-architect": ["ai"],
    "rust-systems-developer": ["rust"],
    "devops-engineer": ["team"],
    "content-strategist": ["team"],
    "community-manager": ["community"],
    "venture-strategist": ["community"],
    "technical-writer": ["docs"],
    "ux-strategist": ["ux"],
}

# Map selection numbers to tags for the "what do you build?" question
BUILD_TYPE_MAP = {
    "1": {"label": "Web (React, Vue, Svelte, etc.)", "tags": ["web"]},
    "2": {"label": "Mobile — React Native / Expo", "tags": ["mobile-rn"]},
    "3": {"label": "iOS — Swift / SwiftUI", "tags": ["ios"]},
    "4": {"label": "Backend (API, CLI, services)", "tags": []},
    "5": {"label": "AI / ML / Agent systems", "tags": ["ai"]},
    "6": {"label": "Full-stack (web + backend)", "tags": ["web"]},
}

# Known MCPs the system integrates with
KNOWN_MCPS = [
    "EXA",
    "Firecrawl",
    "Greptile",
    "Supabase",
    "Sequential Thinking",
    "Context7",
]


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def find_settings_path() -> Path | None:
    """Locate Intent's settings.json based on the current platform."""
    system = platform.system()
    if system == "Darwin":
        path = Path.home() / "Library" / "Application Support" / "intent" / "settings.json"
    elif system == "Linux":
        path = Path.home() / ".config" / "intent" / "settings.json"
    elif system == "Windows":
        appdata = os.environ.get("APPDATA", "")
        if not appdata:
            return None
        path = Path(appdata) / "intent" / "settings.json"
    else:
        return None
    return path if path.exists() else None


def find_settings_dir() -> Path:
    """Return the directory where settings.json should live (create if needed)."""
    system = platform.system()
    if system == "Darwin":
        return Path.home() / "Library" / "Application Support" / "intent"
    elif system == "Linux":
        return Path.home() / ".config" / "intent"
    elif system == "Windows":
        appdata = os.environ.get("APPDATA", "")
        if appdata:
            return Path(appdata) / "intent"
    # Fallback — current directory
    return Path.cwd()


def load_json(path: Path) -> dict:
    """Load a JSON file, returning an empty dict on failure."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError) as exc:
        print(f"  Warning: Could not read {path}: {exc}")
        return {}


def read_template(path: Path) -> str:
    """Read a template file and return its contents."""
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"  Warning: Could not read template {path}: {exc}")
        return ""


def backup_file(path: Path) -> Path | None:
    """Create a timestamped backup of an existing file."""
    if not path.exists():
        return None
    timestamp = int(time.time())
    backup_path = path.with_name(f"{path.name}.backup.{timestamp}")
    try:
        shutil.copy2(path, backup_path)
        return backup_path
    except OSError as exc:
        print(f"  Warning: Could not create backup: {exc}")
        return None


def slugify(name: str) -> str:
    """Convert an agent name like 'lead-architect' to a title like 'Lead Architect'."""
    return name.replace("-", " ").title()


def prompt_choice(question: str, options: dict[str, str], allow_multiple: bool = False) -> list[str]:
    """
    Present a numbered menu and return the selected key(s).
    If allow_multiple, the user can enter comma-separated numbers.
    """
    print(f"\n{question}")
    for key, label in options.items():
        print(f"  [{key}] {label}")

    while True:
        raw = input("\n> ").strip()
        if not raw:
            continue
        if allow_multiple:
            choices = [c.strip() for c in raw.replace(" ", ",").split(",") if c.strip()]
            if all(c in options for c in choices):
                return choices
            print("  Invalid selection. Enter comma-separated numbers from the list above.")
        else:
            if raw in options:
                return [raw]
            print("  Invalid selection. Enter a number from the list above.")


def prompt_yes_no(question: str, default: bool = False) -> bool:
    """Prompt for a yes/no answer."""
    suffix = "[Y/n]" if default else "[y/N]"
    raw = input(f"\n{question} {suffix} ").strip().lower()
    if not raw:
        return default
    return raw in ("y", "yes")


def prompt_checklist(question: str, items: list[str]) -> list[str]:
    """Present a checklist and return selected items."""
    print(f"\n{question}")
    for i, item in enumerate(items, 1):
        print(f"  [{i}] {item}")
    print("  [0] None of these")

    while True:
        raw = input("\nEnter numbers (comma-separated, or 0 for none): ").strip()
        if raw == "0":
            return []
        choices = [c.strip() for c in raw.replace(" ", ",").split(",") if c.strip()]
        try:
            indices = [int(c) for c in choices]
            if all(1 <= i <= len(items) for i in indices):
                return [items[i - 1] for i in indices]
        except ValueError:
            pass
        print("  Invalid selection. Enter comma-separated numbers from the list above, or 0.")


# ---------------------------------------------------------------------------
# Interview
# ---------------------------------------------------------------------------

def run_interview() -> dict:
    """Conduct the user interview and return the collected answers."""
    # ANSI Colors
    G = "\033[32m"
    B = "\033[34m"
    BOLD = "\033[1m"
    NC = "\033[0m"

    print(f"\n{B}{BOLD}")
    print("    _   __                 ____                             ")
    print("   / | / /___ _____  ____ / __ )____ _____  ____  ____  ____ _")
    print("  /  |/ / __ `/ __ \/ __ / __  / __ `/ __ \/ __ `/ __ \/ __ `/")
    print(" / /|  / /_/ / / / / /_/ / /_/ / /_/ / / / / /_/ / / / / /_/ / ")
    print(f"/_/ |_/\__,_/_/ /_/\____/_____/\__,_/_/ /_/\__,_/_/ /_/\__,_/  {NC}")
    print(f"\n          {G}{BOLD}INTENT AGENT ORCHESTRATION SUBSTRATE{NC}")
    print(f"               {B}--- Founder's Edition ---{NC}\n")
    print("  This substrate configures Augment Intent with a 21-agent team")
    print("  and a 4-Gate verification pipeline tailored to your vision.\n")

    answers = {
        "tags": set(),
        "tech_stack": "",
        "mcps": [],
        "build_type_label": "",
    }

    # 1. What do you build?
    build_options = {k: v["label"] for k, v in BUILD_TYPE_MAP.items()}
    choice = prompt_choice("What do you primarily build?", build_options)[0]
    selected = BUILD_TYPE_MAP[choice]
    answers["tags"].update(selected["tags"])
    answers["build_type_label"] = selected["label"]

    # 2. Tech stack
    print("\nWhat's your tech stack? (e.g. 'Next.js, TypeScript, Tailwind, Supabase')")
    answers["tech_stack"] = input("> ").strip()

    # Detect additional tags from tech stack keywords
    stack_lower = answers["tech_stack"].lower()
    if "rust" in stack_lower:
        answers["tags"].add("rust")
    if any(kw in stack_lower for kw in ["react native", "expo", "rn"]):
        answers["tags"].add("mobile-rn")
    if any(kw in stack_lower for kw in ["swift", "swiftui", "uikit"]):
        answers["tags"].add("ios")
    if any(kw in stack_lower for kw in ["langchain", "langraph", "langgraph", "llm", "openai", "anthropic", "agent"]):
        answers["tags"].add("ai")

    # 3. MCPs
    answers["mcps"] = prompt_checklist(
        "Which MCP servers do you have installed?",
        KNOWN_MCPS,
    )

    # 4. Team vs solo
    is_team = prompt_yes_no("Do you work on a team (vs. solo)?", default=False)
    if is_team:
        answers["tags"].add("team")

    # 5. Optional extras
    has_docs = prompt_yes_no("Do you maintain documentation or developer guides?", default=False)
    if has_docs:
        answers["tags"].add("docs")

    has_community = prompt_yes_no("Do you manage a community (Discord, forum, etc.)?", default=False)
    if has_community:
        answers["tags"].add("community")

    wants_ux = prompt_yes_no("Would you like a UX Strategist agent?", default=False)
    if wants_ux:
        answers["tags"].add("ux")

    return answers


# ---------------------------------------------------------------------------
# Agent selection
# ---------------------------------------------------------------------------

def select_agents(tags: set[str]) -> list[str]:
    """Determine which agents to install based on the user's tags."""
    agents = list(CORE_AGENTS)

    for agent, triggers in CONDITIONAL_AGENTS.items():
        if any(t in tags for t in triggers):
            agents.append(agent)

    return agents


# ---------------------------------------------------------------------------
# Configuration builder
# ---------------------------------------------------------------------------

def build_config(
    agents: list[str],
    answers: dict,
    templates_dir: Path,
) -> dict:
    """
    Build the configuration dict to merge into settings.json.

    Returns a dict with:
      - behaviorPromptOverrides: {spec-writer: str, developer: str}
      - custom-specialists: [{id, name, description, model, behaviorPrompt}, ...]
    """
    timestamp = int(time.time())
    specialists_dir = templates_dir / "specialists"

    # Read override templates
    coordinator_prompt = read_template(templates_dir / "coordinator-override.md")
    developer_prompt = read_template(templates_dir / "developer-override.md")

    # Filter MCP sections in coordinator prompt based on user's MCPs
    if coordinator_prompt and answers.get("mcps"):
        coordinator_prompt = _filter_mcp_sections(coordinator_prompt, answers["mcps"])

    # Build behavior prompt overrides
    behavior_overrides = {}
    if coordinator_prompt:
        behavior_overrides["spec-writer"] = coordinator_prompt
    if developer_prompt:
        behavior_overrides["developer"] = developer_prompt

    # Build custom specialists array
    custom_specialists = []
    for agent_slug in agents:
        template_path = specialists_dir / f"{agent_slug}.md"
        prompt = read_template(template_path)
        if not prompt:
            print(f"  Warning: No template found for {agent_slug}, using placeholder")
            prompt = f"You are the {slugify(agent_slug)}. Follow the Universal Agent Protocol."

        custom_specialists.append({
            "id": f"custom-{agent_slug}-{timestamp}",
            "name": slugify(agent_slug),
            "description": _agent_description(agent_slug),
            "model": "claude-code:default",
            "behaviorPrompt": prompt,
        })

    return {
        "behaviorPromptOverrides": behavior_overrides,
        "custom-specialists": custom_specialists,
    }


def _filter_mcp_sections(prompt: str, user_mcps: list[str]) -> str:
    """
    Filter MCP-specific sections in the coordinator prompt.
    Keeps sections for MCPs the user has, removes others.
    Lines starting with '<!-- If you have' are conditional markers.
    """
    # Normalize user MCPs to lowercase for comparison
    user_mcps_lower = {m.lower() for m in user_mcps}

    lines = prompt.split("\n")
    result = []
    skip_until_next_section = False

    for line in lines:
        stripped = line.strip()

        # Detect conditional MCP comments
        if stripped.startswith("<!-- If you have") and stripped.endswith("-->"):
            # Extract MCP names from the comment
            # Format: <!-- If you have EXA / Firecrawl installed -->
            inner = stripped.replace("<!-- If you have", "").replace("installed -->", "").strip()
            mentioned = [m.strip().lower() for m in inner.replace("/", ",").split(",")]

            # Keep section if user has ANY of the mentioned MCPs
            has_mcp = any(m in user_mcps_lower for m in mentioned)
            if has_mcp:
                skip_until_next_section = False
                # Don't include the comment itself, just the content
                continue
            else:
                skip_until_next_section = True
                continue

        # If we're skipping and hit an empty line or next comment, stop skipping
        if skip_until_next_section:
            if stripped.startswith("<!-- If you have") or stripped.startswith("##") or stripped.startswith("---"):
                skip_until_next_section = False
                # Re-process this line
                if stripped.startswith("<!-- If you have"):
                    inner = stripped.replace("<!-- If you have", "").replace("installed -->", "").strip()
                    mentioned = [m.strip().lower() for m in inner.replace("/", ",").split(",")]
                    has_mcp = any(m in user_mcps_lower for m in mentioned)
                    skip_until_next_section = not has_mcp
                    continue
                else:
                    result.append(line)
            # Skip content lines belonging to an uninstalled MCP
            continue

        result.append(line)

    return "\n".join(result)


def _agent_description(slug: str) -> str:
    """Return a one-line description for each agent."""
    descriptions = {
        "lead-architect": "System design, ADRs, technology evaluation, Mermaid diagrams",
        "venture-architect": "0-to-1 strategy, technical moat building, substrate audit",
        "product-owner": "PRDs, feature breakdown, user stories, prioritization",
        "qa-engineer": "Test suite execution, coverage verification, Gate 3",
        "research-analyst": "Technology research, competitive analysis, enrichment pipeline",
        "devils-advocate": "Risk review, assumption challenging, confidence scoring, Gate 1",
        "security-specialist": "OWASP audits, dependency scanning, threat modeling, Gate 2",
        "code-auditor": "Spec-vs-implementation comparison, gap analysis, Gate 2",
        "code-simplifier": "Complexity reduction, dead code removal, readability improvement",
        "performance-engineer": "Cross-platform optimization, Core Web Vitals, profiling",
        "design-systems-specialist": "Design tokens, component libraries, WCAG compliance",
        "ui-validator": "Visual regression testing, viewport validation, Gate 4",
        "mobile-developer": "React Native / Expo optimization, FlashList, Reanimated, Hermes",
        "ios-developer": "SwiftUI patterns, Xcode tooling, Swift concurrency",
        "ai-agent-architect": "LangGraph, agent design, LLM integration patterns",
        "rust-systems-developer": "Ownership patterns, async runtime, unsafe auditing",
        "devops-engineer": "CI/CD pipelines, deployment, infrastructure as code",
        "content-strategist": "Content planning, editorial workflow, content governance",
        "community-manager": "Discord/Telegram management, engagement strategy",
        "venture-strategist": "Market sizing, competitive analysis, pricing strategy",
        "technical-writer": "API documentation, developer guides, technical content",
        "ux-strategist": "User research, interaction design, conversion optimization",
    }
    return descriptions.get(slug, f"Specialist: {slugify(slug)}")


# ---------------------------------------------------------------------------
# Writer
# ---------------------------------------------------------------------------

def apply_config(
    settings_path: Path,
    new_config: dict,
    all_agents_prompt: str,
    dry_run: bool = False,
) -> bool:
    """
    Merge new_config into settings.json and write workspace-config.json.
    Returns True on success.
    """
    settings_dir = settings_path.parent

    # Load existing settings (or start fresh)
    if settings_path.exists():
        existing = load_json(settings_path)
    else:
        existing = {}

    # Merge behaviorPromptOverrides (preserve existing keys not being overwritten)
    overrides = existing.get("behaviorPromptOverrides", {})
    overrides.update(new_config.get("behaviorPromptOverrides", {}))
    existing["behaviorPromptOverrides"] = overrides

    # Replace custom-specialists entirely (these are managed by the installer)
    existing["custom-specialists"] = new_config.get("custom-specialists", [])

    # Validate the JSON is serializable
    try:
        output = json.dumps(existing, indent=2, ensure_ascii=False)
    except (TypeError, ValueError) as exc:
        print(f"\n  ERROR: Generated invalid JSON: {exc}")
        return False

    if dry_run:
        print("\n--- DRY RUN: settings.json would contain ---")
        # Show a summary instead of the full output (which can be very long)
        overrides_keys = list(existing.get("behaviorPromptOverrides", {}).keys())
        specialists = [s["name"] for s in existing.get("custom-specialists", [])]
        print(f"  behaviorPromptOverrides: {overrides_keys}")
        print(f"  custom-specialists ({len(specialists)}): {specialists}")
        print(f"  Total JSON size: {len(output)} bytes")
        print("--- END DRY RUN ---")
        return True

    # Backup existing settings
    if settings_path.exists():
        backup = backup_file(settings_path)
        if backup:
            print(f"\n  Backup created: {backup}")

    # Ensure directory exists
    settings_dir.mkdir(parents=True, exist_ok=True)

    # Write settings.json
    try:
        with open(settings_path, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"  Written: {settings_path}")
    except OSError as exc:
        print(f"\n  ERROR: Could not write settings.json: {exc}")
        return False

    # Write workspace-config.json with the all-agents prompt
    if all_agents_prompt:
        workspace_config_path = settings_dir / "workspace-config.json"
        workspace_config = {}
        if workspace_config_path.exists():
            workspace_config = load_json(workspace_config_path)
        workspace_config["allAgentsPrompt"] = all_agents_prompt

        try:
            ws_output = json.dumps(workspace_config, indent=2, ensure_ascii=False)
            with open(workspace_config_path, "w", encoding="utf-8") as f:
                f.write(ws_output)
            print(f"  Written: {workspace_config_path}")
        except OSError as exc:
            print(f"\n  Warning: Could not write workspace-config.json: {exc}")

    # Verify by re-reading
    try:
        with open(settings_path, "r", encoding="utf-8") as f:
            verified = json.load(f)
        specialist_count = len(verified.get("custom-specialists", []))
        print(f"  Verified: settings.json is valid JSON ({specialist_count} specialists)")
    except (json.JSONDecodeError, OSError) as exc:
        print(f"\n  WARNING: Verification failed: {exc}")
        return False

    return True


# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------

def print_summary(agents: list[str], answers: dict, settings_path: Path, dry_run: bool):
    """Print a human-readable summary of what was installed."""
    prefix = "[DRY RUN] " if dry_run else ""

    print("\n" + "=" * 60)
    print(f"  {prefix}Installation Summary")
    print("=" * 60)

    print(f"\n  Build type:  {answers['build_type_label']}")
    print(f"  Tech stack:  {answers['tech_stack'] or '(not specified)'}")
    print(f"  MCPs:        {', '.join(answers['mcps']) or 'None'}")
    print(f"  Tags:        {', '.join(sorted(answers['tags'])) or 'None'}")

    print(f"\n  Agents installed ({len(agents)}):")

    # Core agents
    print("\n    Core team:")
    for a in agents:
        if a in CORE_AGENTS:
            print(f"      - {slugify(a)}")

    # Conditional agents
    conditional = [a for a in agents if a not in CORE_AGENTS]
    if conditional:
        print("\n    Project-specific:")
        for a in conditional:
            print(f"      + {slugify(a)}")

    action = "Would write to" if dry_run else "Written to"
    print(f"\n  {action}: {settings_path}")

    if not dry_run:
        print("\n  Next steps:")
        print("    1. Restart Augment Intent to pick up the new configuration")
        print("    2. Open a project and try: 'Analyze the architecture of this codebase'")
        print("    3. The Coordinator will delegate to your specialist agents")

    print("\n" + "=" * 60)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Install the Intent Agent Starter Kit into Augment Intent",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview the configuration without writing any files",
    )
    parser.add_argument(
        "--templates-dir",
        type=str,
        default=None,
        help="Path to the templates directory (default: ../templates relative to this script)",
    )
    args = parser.parse_args()

    # Resolve templates directory
    if args.templates_dir:
        templates_dir = Path(args.templates_dir).resolve()
    else:
        # Default: sibling directory to scripts/
        script_dir = Path(__file__).resolve().parent
        templates_dir = script_dir.parent / "templates"

    if not templates_dir.is_dir():
        print(f"ERROR: Templates directory not found: {templates_dir}")
        print("Use --templates-dir to specify the correct path.")
        sys.exit(1)

    # Detect Intent installation
    settings_path = find_settings_path()
    if settings_path:
        print(f"\n  Found Intent settings: {settings_path}")
    else:
        settings_dir = find_settings_dir()
        settings_path = settings_dir / "settings.json"
        print(f"\n  Intent settings.json not found at expected location.")
        print(f"  Will create: {settings_path}")
        if not prompt_yes_no("  Continue?", default=True):
            print("  Aborted.")
            sys.exit(0)

    # Run the interview
    answers = run_interview()

    # Select agents
    agents = select_agents(answers["tags"])
    print(f"\n  Selected {len(agents)} agents based on your answers.")

    # Build the configuration
    print("\n  Building configuration...")
    config = build_config(agents, answers, templates_dir)

    # Read the all-agents prompt
    all_agents_prompt = read_template(templates_dir / "all-agents-prompt.md")

    # Apply
    print("\n  Writing configuration...")
    success = apply_config(settings_path, config, all_agents_prompt, dry_run=args.dry_run)

    if not success:
        print("\n  Installation failed. Check the errors above.")
        sys.exit(1)

    # Summary
    print_summary(agents, answers, settings_path, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
