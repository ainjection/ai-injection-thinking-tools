# AI Injection Thinking Tools

Claude Code skills that make Claude push back and think harder: a roast council, a devil's advocate, clarifying questions, option bursts, grill-me interviews, a goldfish audience panel, anti-slop editing, /goal planning and a notebook-to-skills miner.

## What it makes

Sample runs of the skills on one brief (an undated planner for first-year allotment gardeners).

| | |
|---|---|
| ![align](assets/t-align.jpg) | ![devil](assets/t-devil.jpg) |
| Four decision-critical questions with lettered answers before any work starts (`align`). | Three ranked, evidence-based arguments against the chosen plan (`devil`). |
| ![burst](assets/t-burst.jpg) | ![plan-for-goal](assets/t-plan.jpg) |
| Three genuinely different back-cover hooks, spread on tone (`burst`). | A locked-section plan and a paste-ready `/goal` line (`plan-for-goal`). |
| ![stop-slop](assets/t-slop.jpg) | ![grill-me](assets/t-grill.jpg) |
| AI patterns stripped from a product description, with the list of what was removed (`stop-slop`). | One question at a time, each answer written to disk straight away (`grill-me`). |

## Who it's for

Anyone who uses Claude Code to plan, build or write and is tired of hearing "great idea!". These skills give Claude a job other than agreeing with you: argue the other side, interview you properly, test your work on strangers, strip the AI tells from your writing, and pin a fuzzy brief down to something an agent can finish.

## Skills

| Skill | What it does | Needs |
|---|---|---|
| `roast` | Six persona agents (Contrarian, Expansionist, Logician, Researcher, Buyer, Downside Guard) attack an idea in parallel, then a Judge returns GO / RESHAPE / NOT YET / KILL with the cheapest 48-hour test. | Claude Code subagents; web search for the Researcher |
| `devil` | `/devil 3` gives N ranked, evidence-based arguments against your current decision, with a one-line bottom line. | Nothing extra |
| `align` | `/align 4` asks N numbered clarifying questions with lettered options, then stops until you answer. | Nothing extra |
| `burst` | `/burst 3` gives N genuinely different variations on a stated axis (tone, style, risk) instead of one answer. | Nothing extra |
| `grill-me` | Interviews you one question at a time with pick-from options, and writes every answer to `./grill-me/<topic>-YYYY-MM-DD.md` so long planning chats survive compaction. | Nothing extra |
| `goldfish-audience-check` | Four zero-context reviewers (cold scroller, skeptic, first-time visitor, buyer) score a page, ad, post or video storyboard before it goes live. Includes a storyboard gate for paid AI video runs. | Claude Code subagents; screenshots of the thing; optional image model for the storyboard sheet (may be paid) |
| `stop-slop` | Edits, audits or drafts prose with the AI writing patterns removed, while keeping the writer's voice. Ranked top-20 checklist included. | Nothing extra |
| `plan-for-goal` | Turns any brief into a locked-section plan (scope, out of scope, definition of done, acceptance criteria, verification, turn budget) plus a paste-ready `/goal` one-liner. | Claude Code `/goal` or Codex `/goal` to run the result |
| `notebook-to-skills` | Mines a NotebookLM notebook of how-to material into small, installable Claude Code skills, each with its own triggers and procedure. | The `notebooklm` command-line tool ([notebooklm-py](https://github.com/teng-lin/notebooklm-py)); a Google account with NotebookLM |

## Install

Copy the folders you want from `skills/` into your Claude Code skills folder, then restart Claude Code.

macOS / Linux:

```sh
git clone <this-repo-url> ai-injection-thinking-tools
mkdir -p ~/.claude/skills
cp -r ai-injection-thinking-tools/skills/* ~/.claude/skills/
```

Windows (PowerShell):

```powershell
git clone <this-repo-url> ai-injection-thinking-tools
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force .\ai-injection-thinking-tools\skills\* "$HOME\.claude\skills\"
```

Then type `/roast`, `/devil`, `/align`, `/burst`, `/grill-me` and so on, or just ask in plain words ("roast this idea", "grill me on the launch plan", "audience check this page").

## Requirements

- [Claude Code](https://claude.com/claude-code). `roast` and `goldfish-audience-check` spawn several subagents per run, so they use more of your plan than a normal reply.
- Web search enabled in Claude Code for the `roast` Researcher seat (optional; it reasons without it).
- No Python, Node or ffmpeg needed for the core skills; they are instructions only. `notebook-to-skills` needs Python 3 and notebooklm-py.
- Optional, for the goldfish storyboard sheet: access to an image generation model (paid on most services). The skill tells Claude to confirm the prompt and cost with you before any paid generation.

## Credits

- `stop-slop`: Adapted from [stop-slop](https://hvpandya.com) by Hardik Pandya (MIT, see `skills/stop-slop/LICENSE`), with modes, the voice rule and the ranked top-20 list adapted from Nate Herk's [human-speak](https://github.com/nateherkai/human-speak) (MIT, see `skills/stop-slop/LICENSE-human-speak.txt`). The original upstream README is kept in `skills/stop-slop/README.md`.
- `grill-me`: Adapted from the grill-me skill in Nate Herk's AIS-OS (MIT).
- `roast`: the seated Downside Guard and dissenter, the ruin-risk flag and the ruin cap are adapted from Nate Herk's [roast-room](https://github.com/nateherkai/roast-room) (MIT). The council itself is our own design.
- `devil`, `align` and `burst`: inspired by Jay E / RoboNuggets, "7 Claude Code skills I use every single day". Our own wording and formats.

## Licence

MIT, see [LICENSE](LICENSE). Third-party portions keep their own MIT licences, listed above.

---

Built by AI Injection. If you want more skills like these and help putting them to work, join the AI Injection community on Skool: https://www.skool.com/ai-injection-4241
