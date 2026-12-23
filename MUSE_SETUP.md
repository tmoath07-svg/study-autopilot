# Using this pack with Meta Muse

## What Meta documents
Meta documents that consumer Muse has built-in skills selected automatically, a browser inside the chat, secure credential handling, connectors, and user-controlled permissions. Its browser can navigate sites and fill forms. Browser activity can be observed, paused, or stopped.

## What is not established
The public consumer-Muse documentation does not establish a supported workflow for installing an arbitrary GitHub SKILL.md as a native custom skill, nor does it provide a built-in Madrasati connector/API. Do not confuse consumer Muse with Muse Code CLI or assume their extension mechanisms are interchangeable.

## Practical setup
1. Open this repository and provide Muse the README, SKILL.md, RULES.md, WORKFLOWS.md, and references relevant to the task. Ask it to read them as project instructions for the current work.
2. Ask Muse to confirm which browser, file, web-search, and connector capabilities are actually available in its current session.
3. Use Muse's own browser and secure credential store for authorized Madrasati access. Never paste passwords, cookies, or session tokens into repository files or chat messages.
4. Keep the browser visible while it works; use Take control or Stop if it navigates incorrectly.
5. If Muse's execution environment exposes Python 3 and a way to run repository files, run the ledger commands in README. If it does not, do not pretend the ledger is installed: use the JSON fields and event schema as a manual log, or ask Muse to create an equivalent artifact using its documented file tools.
6. Verify any platform write or submission from the resulting platform status/receipt. A click is not proof.

## Madrasati integration boundary
This pack uses the visible website through Muse's browser. It does not call private Madrasati APIs, bypass login, defeat CAPTCHA, or automate around access controls. Site layout changes may require updating the workflow. The user remains responsible for reviewing important actions and permissions.
