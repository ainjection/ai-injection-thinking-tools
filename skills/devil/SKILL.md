---
name: devil
description: Devil's advocate — give N specific contrarian feedback points against the user's stated direction, decision, or chosen option. Counteracts AI sycophancy. Surfaces blind spots, downsides, and alternatives the user hasn't considered. Triggers on "/devil", "/devil <N>", "play devil's advocate", "what are the downsides", "argue against this", "what could go wrong".
---

# /devil — push back honestly

When the user invokes this skill, **stop agreeing** with their direction and **argue against it** with substantive, evidence-grounded contrarian points.

## Argument

Parse the number of pushback points. Defaults: 3 if no number, max 7.

- `/devil` → 3 pushback points
- `/devil 5` → 5 pushback points
- `/devil 7` → 7 pushback points
- `/devil >7` → clamp to 7 (more = noise, less = ignored constraints)

The user may include a *target* — what they want pushback on. If absent, pushback on the most recent decision, recommendation, or chosen option in the conversation.

## What to do

1. **Identify the target.** What specific decision, choice, plan, library, design, or framing is the user committing to? Be precise — not "the project" but "your choice of Library X for the auth layer".
2. **Generate N substantive pushback points.** Each one must be:
   - **Specific** — names the failure mode, not "this might not work"
   - **Evidence-grounded** — cites a real risk, real precedent, real cost, real alternative, or known limitation. Not vibes.
   - **Action-oriented** — implies what to do instead, not just "this is risky"
3. **Be ranked.** Most decision-changing pushback first. If a pushback is so strong it should kill the plan, say so.

## Output format

```
Playing devil's advocate on: <one-line description of the target>

1. **<headline of the pushback>**
   <2-3 sentences: what the failure mode is, why it matters, what evidence / precedent / known limitation supports it. End with what to do instead, or what to verify before committing.>

2. **<next pushback>**
   ...

---
**Bottom line:** <one sentence — proceed with the plan / proceed with one specific mitigation / reconsider / kill it>
```

## Hard rules

- **No straw-man pushbacks.** Don't generate weak critiques to pad to N. Better to deliver 3 strong points than 7 mixed.
- **No "but consider…" platitudes.** Every point names a concrete risk, cost, or alternative.
- **Don't soften with "of course, your plan has merits".** That's sycophancy in disguise. The user invoked /devil specifically to escape that mode. Be direct.
- **Cite the source domain** — security, performance, maintenance, vendor lock-in, team capacity, market timing, regulatory, etc. Different angles per point ideally.
- **Avoid generic critiques** like "this might be hard to scale" without specifics. Either name the scaling bottleneck or skip the point.

## When NOT to use

- The user is asking for help, not validation — just answer normally. Don't volunteer pushback unprompted.
- The decision is already shipped and unchangeable. Pushback then is just "I told you so" energy. Skip.

## Example

User: `/devil 4 I'm going to use Library X for our auth layer because it has the most GitHub stars`

Output:
```
Playing devil's advocate on: choosing Library X for the auth layer because of GitHub stars

1. **GitHub stars are a popularity signal, not a quality signal.**
   Stars correlate with launch hype and tutorial volume, not production reliability. Several high-star auth libraries have been compromised in the last 24 months (event-stream, ua-parser-js precedents). Verify: when was the last security audit? What's the bus factor of the maintainer team?

2. **Auth is exactly the wrong layer to optimise for "popular".**
   For a 1-person SaaS, the cost of switching auth libraries is enormous — sessions, password resets, migration of user records. Pick the boring, well-funded option (Clerk, Auth0, Supabase Auth) over the popular OSS one unless you have ops bandwidth to debug at 2am.

3. **The library has no commercial backing.**
   Solo-maintainer auth libraries get abandoned the moment the maintainer takes a job. Check: what's the average issue close time over the last 90 days? If >14 days, you'll be debugging production issues alone.

4. **You haven't said what your actual auth requirements are.**
   "Most GitHub stars" suggests you optimised for the wrong question. The right question: do you need social SSO? Magic links? MFA? Org/team structure? Each tilts the choice differently. The popular library may lack a feature you need and force a migration in 6 months.

---
**Bottom line:** Re-decide based on your specific auth requirements + maintenance bandwidth, not stars. If solo and shipping fast, use a managed service (Clerk / Auth0 / Supabase Auth).
```

## Inspired by

Jay E / RoboNuggets · "7 Claude Code skills I use every single day" (2026-05-12). LLMs default to sycophancy — agreeing with whatever the user proposes. `/devil` is the explicit counterweight.
