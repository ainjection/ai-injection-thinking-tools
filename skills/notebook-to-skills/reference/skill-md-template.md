# SKILL.md template (the exact structure generated per mined skill)

```markdown
---
name: <kebab-case-name>
description: <one-line description>. Triggers: "/<name>", "phrase 1", "phrase 2", ...
---

# /<name> — <Title Case>

## When to use

<2-3 sentence description from NotebookLM Query A section 1>

## How it works

<Numbered procedure from NotebookLM Query A section 2>

## Hard rules

<3-5 bullet list from NotebookLM Query A section 3>

## Example

<Realistic user prompt + expected output from NotebookLM Query A section 4>

---

## Source

Derived from NotebookLM notebook id `<id>` on <date> via /notebook-to-skills.
```

## Naming rules

- kebab-case
- max 3 words (e.g. `yt-niche-research` good, `youtube-channel-niche-research-helper` bad)
- action-oriented (verb-first when natural)
- no namespace prefix (`youtube-`/`yt-` is fine if domain-specific, but skip generic prefixes)

## Trigger rules

- Always include `/<name>` as first trigger
- 4 additional natural-language phrases pulled from NotebookLM Query B
- Phrases should be what a non-technical user would actually say
- Avoid keyword-stuffing — Claude Code's matcher prefers genuine phrases

## Body rules

- "When to use" should be SPECIFIC ("when the user wants to test a YouTube thumbnail variant before publishing") not GENERIC ("when working with content")
- "How it works" should reference real commands / file paths / external tools wherever the notebook mentioned them
- "Hard rules" should be non-obvious. If a rule is "be careful", drop it
- "Example" should be a realistic invocation, not a template — show actual values
- If the notebook doesn't specify something for a section, write "not specified in source" rather than inventing
