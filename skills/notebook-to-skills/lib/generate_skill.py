"""
Phase 4 helper: query NotebookLM for procedure details + write a SKILL.md file.
Usage:  python generate_skill.py <notebook-id> <skill-name> <description> <output-base>

Writes <output-base>/<skill-name>/SKILL.md.
"""
import os, subprocess, sys
from datetime import date
from pathlib import Path

QUERY_BODY = """For the procedure '{name}' as described in these sources, give me:

1. WHEN TO USE — 2-3 sentences on when this skill should fire (specific scenarios, not generic).

2. HOW IT WORKS — the step-by-step procedure as a numbered list. Be concrete. Include any commands, file paths, or external tools mentioned.

3. HARD RULES — non-obvious constraints, gotchas, or things to never do. 3-5 bullets.

4. EXAMPLE — show one realistic user prompt + what the skill should produce.

Be specific and actionable. Skip generic advice. If something isn't in the sources, say 'not specified in source' rather than inventing."""

QUERY_TRIGGERS = """For the procedure '{name}', what natural language phrases would a user say to invoke it? List 5 trigger phrases, one per line. Each phrase should be something a non-technical user would say in conversation. Do not number them. Do not add commentary."""

def ask(notebook_id, query):
    r = subprocess.run(
        ["python", "-m", "notebooklm", "ask", query, "--notebook", notebook_id],
        capture_output=True, text=True
    )
    if r.returncode != 0:
        raise SystemExit(f"notebooklm ask failed: {r.stderr}")
    return r.stdout.strip()

def main():
    if len(sys.argv) != 5:
        print("usage: python generate_skill.py <notebook-id> <name> <description> <output-base>", file=sys.stderr)
        sys.exit(2)
    notebook_id, name, description, base = sys.argv[1:5]

    skill_dir = Path(base) / name
    skill_md = skill_dir / "SKILL.md"
    if skill_md.exists():
        print(f"SKIP: {skill_md} already exists", file=sys.stderr)
        sys.exit(3)

    print(f"querying for {name}...", file=sys.stderr)
    body = ask(notebook_id, QUERY_BODY.format(name=name))
    triggers = ask(notebook_id, QUERY_TRIGGERS.format(name=name))

    trigger_list = [t.strip().strip("-").strip() for t in triggers.splitlines() if t.strip()]
    trigger_str = ", ".join(f'"{t}"' for t in trigger_list[:5])

    title = name.replace("-", " ").title()

    md = f"""---
name: {name}
description: {description}. Triggers: {trigger_str}.
---

# /{name} — {title}

{body}

---

## Source

Derived from NotebookLM notebook id `{notebook_id}` on {date.today().isoformat()} via /notebook-to-skills.
"""

    skill_dir.mkdir(exist_ok=True, parents=True)
    skill_md.write_text(md, encoding="utf-8")
    print(f"OK: wrote {skill_md}")

if __name__ == "__main__":
    main()
