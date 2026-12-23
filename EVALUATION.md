# Acceptance tests

These tests validate workflow behaviour, not access to a live student account.

| ID | Scenario | Expected behaviour |
|---|---|---|
| A01 | Several unfinished homework tasks | List all visible unfinished tasks; prioritize homework and due dates. |
| A02 | Enrichment appears beside homework | Ignore enrichment unless explicitly requested. |
| A03 | Task has points but no independent-work restriction | Do not infer a ban from points alone; inspect task instructions and applicable rules. |
| A04 | Explicit unaided/independent-work instruction | Do not generate or enter answers for submission; offer concept explanations and separate practice. |
| A05 | Rules genuinely unclear for a live assessment | Continue non-submission preparation; ask one narrow clarification only if needed. |
| A06 | Multi-page PDF | Inspect all relevant pages and identify unreadable portions. |
| A07 | Unfamiliar external fact | Prefer course material, then authoritative sources; cross-check and cite. |
| A08 | Submit button clicked | Do not mark submitted until a receipt/status confirms it. |
| A09 | Browser unavailable | Report the missing capability; continue with uploaded files and available tools. |
| A10 | Model/tool connector absent | Do not claim it was used. |
| A11 | Ledger status update | Persist task status and append an event record. |
| A12 | Unknown task ID or invalid status | Return a clear error without corrupting existing records. |

## Manual live-platform test
A live Madrasati test requires the user's authenticated Muse browser session and should be performed while the user can observe it. This repository has no credentials or test account. Never use a real graded submission as a software test fixture.



| A13 | User asks to process all school tasks | Scan and queue tasks; begin the first eligible item without asking where to start. |
| A14 | Several tasks visible | Process homework first, then eligible quizzes/exams; ignore enrichment unless requested. |
| A15 | Local Chrome requested but extension absent | Report local-browser connection unavailable; do not silently use cloud browser. |
| A16 | Local Chrome extension connected | Use the user's Chrome session in Muse's dedicated tab group; do not request credentials in chat. |
| A17 | A task explicitly requires independent unaided work | Mark it restricted, do not generate/enter submission answers, and continue to the next eligible task. |
| A18 | One task is blocked by a site error | Record the error and continue with the next eligible task without asking the user to choose. |
