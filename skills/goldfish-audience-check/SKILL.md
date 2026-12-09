---
name: goldfish-audience-check
description: Audience check with a panel of fresh "goldfish" reviewers (our own build of the Elephant-Goldfish Model idea). Before a website, landing page, ad set, carousel, reel, social post, product listing or video STORYBOARD goes to a client or goes live, 4 subagents with zero context judge it as the strangers who will actually see it (cold scroller, skeptic, first-time visitor, buyer) and score it. Also the storyboard gate before ANY paid video generation. Triggers: "audience check", "goldfish check", "goldfish this", "storyboard gate", "will people get this".
---

# Goldfish audience check

Every customer starts as a goldfish: no context, no memory, one second of patience. I (the elephant) know the project too well to see what is missing. So strangers judge it first. The elephant/goldfish framing comes from the Elephant-Goldfish Model (EGM) review method; the panel itself is ours.

## When
- Websites and landing pages (your own, client sites, preview deployments).
- Ads, UGC scripts, carousels, thumbnails, social posts and captions, community posts, product or book listings.
- **Storyboard gate:** every video storyboard or shot list BEFORE a paid AI video run (Seedance, Kling, Veo, Google Flow agent jobs and similar). Reviewing a list of shots costs nothing; a bad render costs credits.
- Finished video files need a different review (watch the render itself); this is for pages, posts and storyboards.
- Skip it for tiny fixes (one headline, a typo).

## Storyboard preview (cheap picture check before any paid video)
After the written prompt passes and BEFORE asking the user to approve the paid run, turn the exact video prompt into one picture and look at it:
1. Image prompt = "Turn the video prompt below into ONE finished storyboard contact sheet: 9 to 12 numbered panels in time order, 16:9 panels, each panel showing that moment's framing, subject, action and camera position, with its timestamp written small under the panel. Same character, wardrobe and location in every panel." + a blank line + the full video prompt unchanged. Attach the same character/product refs the video will use.
2. Generate it on the cheapest capable image model you have (a free tier if one is available). Set 16:9 explicitly, or you may get a square sheet.
3. Read it panel by panel against the prompt: is every beat there, in order, with the right subject count, wardrobe, props and camera? Any beat missing or merged (e.g. "she walks into the building" silently dropped) means fix the prompt and re-sheet before spending anything.
4. Show the user the sheet together with the prompt and the cost, then wait for their go-ahead. Confirm the prompt and cost with the user before any paid generation.

Idea credit: a metricsmule livestream (YouTube AzAWEFeKWcU, 25:49-33:48) showed this storyboard-sheet check working.

## Prompt length check (every paid video prompt)
Count characters before submitting. Paste boxes can cut long prompts silently: one tool cut a 30 s prompt at about 10,000 characters and the last 3 s never rendered. Keep every video prompt under 9,000 characters (about 1,400 words); if it is longer, tighten it (cut repeated locks, merge beats) rather than trusting the box. After a long-prompt render, check the final seconds actually happened.

## How to run it
1. Get the thing into a form a stranger sees: screenshots at phone size (390px wide) and desktop for pages, the image files for ads, the storyboard as a numbered second-by-second list. Never send my notes, plans or reasoning.
2. Spawn the 4 reviewers below **in one message, in parallel**, each a fresh `Agent` (general-purpose). Each prompt holds ONLY: its persona, the artefact paths or URL, and the output format. No project history.
3. Collect, de-duplicate, rank: anything 2+ reviewers flag is real. Fix what is real and cheap myself. Anything that changes direction (offer, price, hook, style) goes to the user as a short pick-list, because they decide.
4. Re-run only the reviewers whose score was under 6, once, on the fixed version.

## The panel (paste one persona per agent)
- **Cold scroller:** "You are scrolling a phone feed fast. You see this for ONE second. Say: what is being sold or offered, who it is for, would you stop (yes/no), and what you would read first. If you cannot tell in one second, say so."
- **Skeptic:** "You have been burned by online offers before. Find every claim without proof, every vague promise, anything that feels like AI filler or a scam, anything a platform ad reviewer would reject (health, money or before/after claims). Quote it."
- **First-time visitor:** "You have never heard of this brand. Go through it top to bottom. Where are you confused, what words don't you understand, what is missing (price, what happens next, who is behind it), and where would you leave? Check that every button or link does something."
- **Buyer:** "You are the target customer with money ready: <one line on who, e.g. a daughter buying a 70th birthday gift; a small business owner comparing tools>. What would make you buy now, what stops you, what question is unanswered, and what would you compare it against?"

Each reviewer ends with: `SCORE x/10 (would this work on real people)`, then `TOP 3 PROBLEMS` (quote text or describe where on screen), then `ONE CHANGE that would help most`. No praise.

For storyboards add to every prompt: "This is a plan for a short video, second by second. Point out any shot that could be misread, any claim with nothing shown to back it, where the hook is weak in the first second, and where cause and effect is not shown on screen."

## Output to the user
One message: average score before and after, the 3 fixes that mattered, and any decision they need to make as options. Never forward raw reviewer reports.
