---
name: burst
description: Force the agent to produce N distinct variations of an output instead of a single answer. Use for design / copy / images / approaches / naming / any creative or decision-heavy work where exploring options is faster than refining one. Triggers on "/burst", "/burst <N>", "give me variations", "show me N options", "N versions of this", "three different ways to <X>".
---

# /burst — N options, not one

When the user invokes this skill, **generate N genuinely different variations** of the requested output. Re-invoking on a chosen variation drills deeper into that direction.

## Argument

Parse the count. Defaults: 3 if no number, max 6.

- `/burst` → 3 variations
- `/burst 3` → 3 variations
- `/burst 5` → 5 variations
- `/burst >6` → clamp to 6 (more = users can't compare effectively)

After the count, the rest is the *target* — what to vary. If omitted, vary the most recently produced output or implied next step in the conversation.

## Spread, not micro-variation

The N variations must explore **meaningfully different directions** along whatever axis matters most for the target. NOT three near-identical outputs with tiny wording changes.

| Target type | Spread axis to use |
|---|---|
| Slide / design | aesthetic style (minimal / editorial / playful / brutalist / glassmorphic) |
| Copy (headline, post, email) | tone (direct / story / contrarian / data-led / personal) |
| Naming (product, file, project) | semantic family (descriptive / metaphorical / abstract / made-up word / acronym) |
| Code approach | pattern (procedural / OOP / functional / event-driven / declarative) |
| Decision options | risk profile (safe / balanced / bold) |
| Image prompt | composition or palette (close-up / wide / overhead / iso / neon / pastel) |
| Schedule / plan | tempo (slow & thorough / balanced / fast & minimal) |

If unsure which axis matters most, **state the axis you're spreading on** in your output so the user can redirect ("actually vary the tone, not the layout").

## Output format

```
Burst on: <one-line description of the target>
Spread axis: <what you're varying — palette, tone, approach, etc.>

## Option A — <short distinctive label>
<the actual variation>

## Option B — <short distinctive label>
<the actual variation>

## Option C — <short distinctive label>
<the actual variation>

---
Reply with `A`, `B`, or `C` (or `mix A+B`, `extend B with X`) to continue from that option.
You can re-invoke `/burst 3` on any choice to drill deeper.
```

## Hard rules

- **No graduated variations** ("slightly more minimal", "a bit bolder"). Make each option a *committed* choice in its direction, not a halfway compromise.
- **Use distinct labels per option** (not "Option 1, Option 2, Option 3"). Labels make it easy to reference later ("the editorial one", "the brutalist one").
- **Each option stands alone.** No "see option A but with X different". Spell out the whole variation each time.
- **No favourites in the output.** Don't bias the user with "Option C is the strongest". They'll pick based on their context, not yours. Reserve evaluation for if/when they ask.

## When NOT to use

- The user wants a final answer, not a menu. Reading the room: "Should I do X or Y?" wants you to recommend, not /burst 2.
- The output is a single canonical fact (a definition, a quote, a calculation). There are no "variations" of `2+2`.
- The user already chose a direction and just wants execution.

## Example

User: `/burst 3 a hero headline for a UK neighbourhood bakery landing page`

Output:
```
Burst on: hero headline for a UK neighbourhood bakery landing page
Spread axis: tone (direct / urgency / value-led)

## Option A — Direct & Functional
Fresh sourdough, baked here before 7am.

## Option B — Urgency / Reassurance
Sold out by ten most days. Order tonight, collect warm tomorrow.

## Option C — Value-led / Authority
The bakery three local cafes buy their bread from.

---
Reply with `A`, `B`, or `C` (or `mix A+B`, `extend B with X`) to continue from that option. You can re-invoke `/burst 3` on any choice to drill deeper.
```

## Inspired by

Jay E / RoboNuggets · "7 Claude Code skills I use every single day" (2026-05-12). The steering metaphor: forcing the agent to produce N options at once = the user sees multiple targets simultaneously and picks the one closest to their actual goal — much faster than refining one wrong direction through 5 prompt cycles.
