"""
Phase 2 helper: query NotebookLM for procedural patterns + parse into a structured list.
Usage:  python mine_candidates.py <notebook-id>
Outputs JSON list of {name, description, trigger} to stdout.
"""
import json, re, subprocess, sys

QUERY = """List every distinct procedural pattern, 'how to do X' workflow, or repeatable method described in these sources. For each, output exactly this format on its own line:

SKILL_NAME | one-line description | sample-trigger-phrase

Use kebab-case names, max 3 words. The description should be max 120 chars. The trigger should be what a user would naturally say to invoke this procedure. Only list patterns that are concrete and repeatable — skip pure facts, opinions, or one-offs. Aim for the 10-15 strongest candidates. Do not include any preamble or commentary — just the list."""

def main():
    if len(sys.argv) != 2:
        print("usage: python mine_candidates.py <notebook-id>", file=sys.stderr)
        sys.exit(2)
    notebook_id = sys.argv[1]
    # Run the notebook query
    r = subprocess.run(
        ["python", "-m", "notebooklm", "ask", QUERY, "--notebook", notebook_id],
        capture_output=True, text=True
    )
    if r.returncode != 0:
        print("STDERR:", r.stderr, file=sys.stderr)
        sys.exit(1)
    raw = r.stdout

    # Parse "name | description | trigger" lines
    candidates = []
    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("---"):
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 3:
            continue
        name = re.sub(r"[^a-z0-9-]", "-", parts[0].lower()).strip("-")
        name = re.sub(r"-+", "-", name)
        if not name or " " in name:
            continue
        candidates.append({
            "name": name,
            "description": parts[1].strip(),
            "trigger": parts[2].strip(),
        })

    json.dump(candidates, sys.stdout, indent=2)
    print()  # trailing newline

if __name__ == "__main__":
    main()
