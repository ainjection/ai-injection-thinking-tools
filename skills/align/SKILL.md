---
name: align
description: Force the agent to ask N numbered clarifying questions before starting work. Each question presents lettered options for fast voice-dictation answering. Use BEFORE expensive work to align understanding and narrow the search space — saves prompts and tokens later. Triggers on "/align", "/align <N>", "align first", "clarify before you start", "ask me questions before doing this".
---

# /align — pause and clarify before acting

When the user wants you to **align understanding before spending tokens** on a task, do this:

## Argument

Parse the number of questions from the invocation. Defaults: 3 if no number provided, max 10.

- `/align` → 3 questions
- `/align 5` → 5 questions
- `/align 7` → 7 questions
- `/align >10` → clamp to 10 (anything more becomes a survey, not alignment)

## What to do

1. **Read the conversation context** — what task is the user asking for? What's ambiguous, underspecified, or has multiple reasonable interpretations?
2. **Identify the N most decision-critical unknowns.** Skip cosmetic questions ("what colour?") unless the task is cosmetic. Focus on **scope**, **constraints**, **acceptance criteria**, **target audience**, **integration points**, **trade-offs**, and **anything that would cause you to throw away work if you guessed wrong**.
3. **Output the questions in this exact format**:

```
1. <Question phrased clearly, ending with ?>
   (a) <Option A — most common / safest choice>
   (b) <Option B — alternative>
   (c) <Option C — if a third meaningful option exists>
   (d) Other — describe in your reply

2. <Next question>
   ...
```

4. Provide **2-4 lettered options per question**. If a question genuinely doesn't fit multiple-choice (e.g. "what's the URL?"), write `(open-ended)` instead of options.
5. After the last question, add one line: *"Reply with `1a 2c 3b` (or whatever combo) — or use voice dictation. I'll proceed once I have your answers."*
6. **STOP.** Do not start the task. Wait for the user's reply.

## Why this format

- **Numbered questions** = the user can answer "1a 2b 3 my own answer" without re-reading the questions.
- **Lettered options** = Aqua/voice-dictation friendly. The user can speak "one A, two B, three" in 5 seconds vs typing full sentences.
- **2-4 options max** = avoids decision paralysis; "Other" handles the long tail.
- **One stop point, not many** = batched alignment is more efficient than a slow 1-question-at-a-time interrogation.

## When NOT to use

- Trivial tasks ("fix this typo") — just do it.
- The user already gave a clear brief — don't ask back what they just answered.
- You only have ONE genuine unknown — just ask it directly without the ceremony.

## Example

User: `/align 4 build me an Airtable automation`

Output:
```
1. What's the trigger that should kick off this automation?
   (a) New record created in a specific table
   (b) Field value changes (e.g. status moves to "Approved")
   (c) Time-based / scheduled
   (d) External webhook from another tool

2. What's the desired output?
   (a) New record in a different Airtable table
   (b) Email/Slack/chat notification
   (c) Update an existing record
   (d) Call an external API / write to another system

3. Which Airtable base does this run on?
   (open-ended)

4. Who's the user — you operating it manually, or end customers triggering it?
   (a) Just me (internal tool)
   (b) Team members (multi-user)
   (c) End customers (public-facing)

Reply with `1a 2b 3 <base name> 4a` (or whatever combo) — or use voice dictation. I'll proceed once I have your answers.
```

Then wait for the reply before doing any work.

## Inspired by

Jay E / RoboNuggets · "7 Claude Code skills I use every single day" (2026-05-12). The steering-metaphor: every prompt is a steer toward target output. Generic prompts widen the cone of possible outcomes → wasted token cycles. `/align` narrows the cone *before* spending.
