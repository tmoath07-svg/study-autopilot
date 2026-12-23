# Study Autopilot

A modular study workflow pack for Meta Muse, with a portable task ledger and auditable workflow. This repository is a companion resource; it is **not** a native Meta Muse skill installer or an official Madrasati connector.

## Contents
- `SKILL.md`: operating guide and entry point.
- `RULES.md`: evidence, privacy, academic-task, and tool-use rules.
- `WORKFLOWS.md`: repeatable workflows for Madrasati, documents, research, and projects.
- `references/`: task-specific operating references.
- `tools/study_ledger.py`: Python 3 standard-library task tracker with append-only JSONL event log.
- `tests/`: automated tests for ledger behaviour.
- `MUSE_SETUP.md`: realistic setup instructions and limitations.
- `EVALUATION.md`: acceptance tests for the agent workflow.

## Main workflow
1. Discover unfinished homework first.
2. Review available quizzes/exams according to actual task instructions.
3. Ignore enrichment unless requested.
4. Inspect the full prompt, rubric, and attachments.
5. Research unfamiliar material and verify responses.
6. Prepare deliverables and interact with the platform only when permitted and supported.
7. Record evidence and verify the resulting state.

## Task ledger
Requires Python 3.9+ and no third-party packages:

```bash
python tools/study_ledger.py add "Math worksheet" --kind homework --course Math --due 2026-12-24
python tools/study_ledger.py list
python tools/study_ledger.py update TASK_ID --status draft_prepared --note "Answers checked against lesson 4"
```

Data is stored locally in `study-data/tasks.json` and `study-data/events.jsonl`. Never store passwords, cookies, session tokens, or API keys in task fields or notes.

## Validation
Run `python -m unittest discover -s tests -v`.

## Important limitation
Meta's consumer Muse has built-in skills, browser access, and connectors, but this repository is not a documented one-click skill installation or a ready-made Madrasati connector. See `MUSE_SETUP.md` before assuming a capability is connected.



## Local browser and autonomous processing
- Preferred browser: the user's personal desktop Chrome through Meta's official Muse Chrome Extension.
- Do not silently fall back to the cloud browser when local browsing was requested.
- When asked to process schoolwork, scan the queue and start the first eligible task automatically; do not ask the user to choose a starting task.
- See [MUSE_SETUP.md](MUSE_SETUP.md) for setup and the iPad limitation.
