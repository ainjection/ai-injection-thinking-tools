---
name: grill-me
description: Interview the user one question at a time, in the current chat, to plan or think through a topic, saving every answer to a project file straight away so long planning chats survive context compaction. Use when the user says "grill me", "interview me", "ask me questions about X", "help me think through X", or a plan needs their input on several points. Adapted from the grill-me idea in Nate Herk's AIS-OS (MIT licence).
---

# Grill me

Interview the user, one question at a time, and write each answer to a file the moment it arrives.

## Setup
1. Pick a short topic slug (e.g. `product-launch`). File: `./grill-me/<topic>-YYYY-MM-DD.md` in the current project (create `./grill-me/` if missing).
2. If a file for this topic already exists, read it first and carry on from the last unanswered question. Do not re-ask answered ones.
3. Write the header: topic, date, goal of the interview in one line.

## Each round
1. Ask ONE question in the chat. Short. Plain words.
2. Give options to pick from (A / B / C, plus "other"). The user picks; never make them write from a blank page.
3. When they answer, IMMEDIATELY append to the file before doing anything else:
   ```
   ## Q<n>: <question>
   Options: A) ... B) ... C) ...
   Answer (exact words): "<the user's reply>"
   Meaning: <one line, what it decides>
   ```
4. Ask the next question based on what they said. Go deeper where the answer is vague.

## Finish
- Stop when the goal is covered, or the user says stop. Append `## Summary` (decisions + open questions) to the file and show the user the summary and the file path.
- If the project keeps a decisions log, offer to copy any real decision into it, quoting the user's exact words.

## Rules
- One question per message. Never batch questions.
- Quote the answer exactly in the file. Never invent or tidy it.
- The file is the source of truth after compaction: re-read it before asking anything.

Credit: idea from Nate Herk's AIS-OS grill-me skill (MIT licence), rewritten.
