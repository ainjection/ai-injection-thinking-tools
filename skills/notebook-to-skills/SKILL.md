---
name: notebook-to-skills
description: Take a NotebookLM notebook full of how-to content (e.g. RoboNuggets tutorials, YouTube-channel-building guides, niche workflow playbooks) and extract atomic Claude Code skills from it. The notebook is the source of truth; each skill is a derived, focused capability with its own triggers and procedure. Use when the user says "make skills from this notebook", "mine skills out of [notebook]", "/notebook-to-skills <id>", "turn this knowledge into agents".
---

# /notebook-to-skills — Notebook → installable Claude Code skills

A NotebookLM notebook is a research-grade knowledge container. This skill **mines** that knowledge into atomic, installable Claude Code skills — one focused capability per skill.

**Example:** A notebook full of RoboNuggets YouTube tutorials becomes a dozen skills (`/coordinate`, `/onboard`, `/align`, `/devil`, `/burst`, `/yt-thumbnail-test`, `/yt-niche-research`, etc.) — each codifying ONE procedural pattern from the source content.

## What makes a good skill candidate

- It's a **procedural pattern** — "how to do X" not "what is X"
- It has **clear triggers** — phrases the user would naturally say to invoke it
- It's **atomic** — one focused capability, not an omnibus
- It has **hard rules** — non-obvious constraints worth codifying
- It would **save effort** if codified vs. re-asking each time

What's NOT a good candidate: pure factual knowledge ("history of Python"), one-off opinions, content that's already in another skill, or vague life advice.

## Defaults

| Knob | Default |
|---|---|
| Output dir | `~/.claude/skills/<skill-name>/` |
| Skill naming | kebab-case, ≤3 words, action-oriented (e.g. `yt-thumbnail-test` not `youtube-thumbnail-testing-helper`) |
| Skill triggers | Always include `/<name>` + 2-3 natural-language phrases |
| Max skills per run | 15 (avoid spam) |
| Sign-off gate | After mining, BEFORE generating any skill file |

## The 5 phases + 1 sign-off gate

```
1. RESOLVE NOTEBOOK + DISCOVER SOURCES    ── auto
2. MINE CANDIDATE SKILLS FROM NOTEBOOK    ── auto (one big NotebookLM query)
3. PRESENT SHORTLIST TO USER              ── GATE 1 (user picks which to generate)
4. GENERATE SKILL FILES (per approved)    ── auto, per-skill notebook queries
5. INSTALL + VERIFY                       ── auto
```

### Phase 1 · Resolve + discover

- Parse user arg (notebook ID, partial ID, or title fragment)
- `python -m notebooklm use <id>` to set active
- `python -m notebooklm summary` to get AI-generated overview
- `python -m notebooklm source list --notebook <id>` to enumerate sources
- These two together tell us the notebook's scope before we mine it

### Phase 2 · Mine candidate skills

Use a focused NotebookLM query designed to extract procedural patterns:

```bash
python -m notebooklm ask "List every distinct procedural pattern, 'how to do X' workflow, or repeatable method described in these sources. For each, output exactly this format on its own line:

SKILL_NAME | one-line description | sample-trigger-phrase

Use kebab-case names, ≤3 words. The description should be ≤120 chars. The trigger should be what a user would naturally say to invoke this procedure. Only list patterns that are concrete and repeatable — skip pure facts, opinions, or one-offs. Aim for the 10-15 strongest candidates."
```

Parse the response into a list of `(name, description, trigger)` tuples.

### Phase 3 · GATE 1 — Present shortlist + get sign-off

Show the candidate list to the user with each item numbered. Ask them to reply with:
- `all` — generate all of them
- `1 3 5 7` — generate specific numbers
- `skip 4 11` — generate all except those numbers

If user replies with edits (e.g. "rename 3 to X", "merge 5+6"), apply and re-confirm.

**STOP** — do not generate any SKILL.md until the user approves.

### Phase 4 · Generate skill files (per approved candidate)

For each approved skill, run two more notebook queries:

**Query A — procedure body:**
```
python -m notebooklm ask "For the procedure '<skill name>' as described in these sources, give me:

1. WHEN TO USE — 2-3 sentences on when this skill should fire (specific scenarios, not generic).
2. HOW IT WORKS — the step-by-step procedure as a numbered list. Be concrete. Include any commands, file paths, or external tools mentioned.
3. HARD RULES — non-obvious constraints, gotchas, or things to never do. 3-5 bullets.
4. EXAMPLE INVOCATION — show one realistic user prompt + what the skill should produce.

Be specific and actionable. Skip generic advice. If something isn't in the sources, say 'not specified' rather than inventing."
```

**Query B — triggers + naming:**
```
python -m notebooklm ask "For the procedure '<skill name>', what natural language phrases would a user say to invoke it? List 5 trigger phrases, one per line, including the slash command form '/<name>'. Each phrase should be something a non-technical user would say in conversation."
```

Combine the two responses into a SKILL.md with this structure:

```markdown
---
name: <skill-name>
description: <one-line description from Phase 2 + key trigger phrases concatenated>
---

# /<skill-name> — <Title>

## When to use

<from Query A, section 1>

## How it works

<from Query A, section 2 — numbered list>

## Hard rules

<from Query A, section 3 — bullets>

## Example

<from Query A, section 4>

## Source

Derived from NotebookLM notebook: <notebook title> (<notebook id>)
Date: <today's date>
```

Save to `~/.claude/skills/<skill-name>/SKILL.md`.

### Phase 5 · Install + verify

- `ls ~/.claude/skills/` to confirm all skills are in place
- Show the user a summary: "N skills installed: /skill-a, /skill-b, /skill-c..."
- One-line per skill so user can scan + decide whether to use any

## Hard rules

1. **Never generate a skill without explicit user approval at Gate 1.** Mining is cheap, generating is expensive (file writes that may need cleanup).
2. **Never invent procedures that aren't in the notebook.** If Query A says "not specified", surface that to the user rather than padding with generic content.
3. **Skill names are kebab-case, ≤3 words.** No "yt-channel-growth-optimization-workflow-helper". Keep it tight.
4. **Don't overwrite existing skills.** If `~/.claude/skills/<name>/` exists, skip with a warning OR rename with a `-v2` suffix and let user pick.
5. **One skill = one capability.** If a procedure has 3 subroutines, that's 4 skills (orchestrator + 3 sub-skills), not one giant skill with sections.
6. **Reference the source notebook** in every generated SKILL.md so future updates can be traced.
7. **Show the user** the Gate 1 shortlist and the final summary, wherever they are reading.

## When NOT to use

- Notebook is mostly factual/encyclopedic (Wikipedia-style) — there's nothing to *do*, only to *know*. Use the regular `notebooklm ask` instead.
- Notebook is < 3 sources — too thin to extract patterns from. Add more sources first.
- The patterns in the notebook are already installed as skills. Check `~/.claude/skills/` first; skip duplicates.

## Files

- [lib/mine_candidates.py](lib/mine_candidates.py) — Phase 2 helper that queries NotebookLM + parses the response into a structured candidate list
- [lib/generate_skill.py](lib/generate_skill.py) — Phase 4 helper that runs the two queries per skill + writes the SKILL.md file
- [reference/skill-md-template.md](reference/skill-md-template.md) — the exact structure to render for each generated skill

## Example flow

```
You:    /notebook-to-skills robonuggets-tutorials

Me:     [mines notebook, returns 12 candidates]
        1. coordinate            — Multi-session project workspace          /coordinate
        2. onboard               — Pull a session into an existing project   /onboard
        3. yt-thumbnail-test     — A/B test YouTube thumbnails               /yt-thumbnail-test
        4. yt-niche-research     — Validate a YouTube niche before posting   /yt-niche-research
        ...
        Reply with `all`, `1 3 5`, or `skip 4 11`.

You:    1 2 4

Me:     [generates /coordinate, /onboard, /yt-niche-research]
        3 skills installed.
        Try: `/yt-niche-research AI for solopreneurs`
```
