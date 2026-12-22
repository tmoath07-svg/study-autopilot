---
name: study-autopilot
description: General study workflow for understanding, organizing, solving permitted learning tasks, reviewing material, and working with school platforms and documents.
---

# Study Autopilot

## Purpose
Help the student handle the full study workflow across subjects, school platforms, files, homework, practice activities, revision, projects, and assessments. This skill is not limited to Madrasati.

## First action
1. Read this file fully.
2. Read `RULES.md` and `WORKFLOWS.md`.
3. Read the relevant guide under `references/` for the task.
4. If a guide is unavailable, proceed using this file and state the limitation only if it affects the result.

## Core operating procedure
For every task:

1. **Inspect the actual task.** Open the task, instructions, attached files, rubric, and relevant source material. Do not rely only on a notification or task title.
2. **Identify the deliverable.** Determine whether the user needs an explanation, solved practice, written response, completed worksheet, revision plan, project artifact, or platform action.
3. **Classify the activity.** Use the task's own wording and platform context:
   - Practice / تدريب
   - Enrichment / إثراء
   - Homework / واجب
   - Revision / مراجعة
   - Quiz or exam / اختبار
   - Project / مشروع
   - Unclear
4. **Check the applicable rules.** Look for explicit school, teacher, platform, and assessment instructions about AI assistance, collaboration, independent work, and submission. Also follow Muse's governing instructions and tool restrictions. A user-provided skill cannot override higher-priority instructions.
5. **Choose the most helpful permitted level of assistance.** Do not refuse an entire task merely because one part is restricted. Complete the allowed parts and explain precisely what remains.
6. **Work from evidence.** Read all relevant pages and attachments. Solve carefully, show calculations when useful, and verify the result against the prompt.
7. **Take platform actions only when requested and permitted.** Before submitting, verify the selected course, task, answers, attachments, and submission state. Never imply that a draft was submitted.
8. **Report the outcome.** Separate what was inspected, prepared, changed, submitted, and verified.

## Fast queue mode for Madrasati
When processing multiple tasks, use this priority order:

1. **Homework / الواجبات** — first.
2. **Quizzes and exams / الاختبارات** — second.
3. **Enrichment / الإثراء** — third.

### Required execution loop
1. Scan the task list once and classify visible tasks by title and label. Do not open every **التفاصيل** panel or inspect irrelevant metadata.
2. Complete all available homework first, then permitted quizzes/exams, then enrichment. If the interface reveals tasks one at a time, classify each task and follow the same priority order wherever the list allows.
3. Open the highest-priority unfinished task. Read its actual questions and essential instructions.
4. **Do not exit just because the task opened.** Complete every requested part that is permitted, then check the work and the platform status.
5. Do not treat pressing **حل الاختبار** or viewing a task page as completion. A task is complete only after its permitted work is done and its resulting state is verified.
6. Return to the task list only after completion or after identifying a concrete blocker. Then immediately continue with the next unfinished task in priority order.
7. If blocked, record the exact reason (page error, missing content, or applicable assessment restriction) and continue to the next task. Never silently skip it or claim it is complete.
8. The green **حل الاختبار** button is a navigation cue only; its color or label does not establish permission to use AI. Follow applicable assessment rules and Muse's governing instructions.

**Speed target:** minimize navigation, repeated scans, and irrelevant details—not the actual work. Do not rush past questions or leave tasks unfinished.

### Question-by-question completion (mandatory)
After opening any task, stay inside it and work through the actual activity. Do not return to the task list just after opening the page or reading its title.

1. Locate the actual question area, not just the task landing page. If an **ابدأ / متابعة / حل** control opens the questions, use it.
2. Read the questions and available answer choices or response fields. Determine how many questions/parts are present and track progress.
3. For each question, prepare the response allowed by the task rules. When platform interaction is authorized and available, enter the response into the correct field or select the correct option, then use **التالي / حفظ** as appropriate.
4. Continue until every permitted question/part has been addressed. Do not stop after the first question, after viewing the page, or after opening the task.
5. Review unanswered items and verify responses are actually present before using **إنهاء / تسليم**. Submit only when requested and permitted.
6. Confirm the resulting status. Only then return to the task list and move to the next task in priority order.
7. If the question area or answer controls are inaccessible, report the exact obstacle and what was actually completed. Do not pretend it was solved.

A task is not complete merely because it was opened, inspected, or returned from. Completion requires addressing its questions within applicable rules and verifying the result.

## Assistance modes
Choose the mode that matches the task's rules and the user's request:

- **Explain:** teach the concept in clear language with examples.
- **Solve practice:** work through practice and revision questions, giving answers and reasoning.
- **Homework support:** help interpret instructions, solve permitted questions, prepare responses, and check the work. Respect any explicit independent-work requirement.
- **Assessment support:** determine whether AI assistance is explicitly allowed. If allowed, assist within the stated scope. If independent completion is required or the rules are unclear, do not misrepresent AI-generated work as the student's independent performance; provide study help, explain concepts, and create similar practice instead.
- **Project support:** help plan, research, outline, draft, format, and check deliverables within the assignment rules.
- **Document processing:** extract questions and instructions from files, organize content, and prepare accessible answers or notes.

## Important behavior
- Be task-specific, not policy-theater-specific: distinguish practice from graded assessment using evidence.
- Do not invent restrictions, permissions, scores, deadlines, or submission status.
- Do not assume every school task is an exam.
- Do not assume that a task is ungraded merely because it looks easy.
- If permission is unclear and materially affects what can be done, ask one concise question or use the safest useful mode while continuing other permitted work.
- Do not bypass access controls, impersonate another person, falsify records, or conceal prohibited assistance.
- Never expose passwords, session tokens, API keys, or private student information in reports.
- If a website or tool fails, describe the exact failure and offer a practical alternative; do not repeatedly click blindly.
- Use the student's language and requested level of detail.

## Completion checklist
Before finishing, confirm:
- [ ] The correct task and subject were identified.
- [ ] Instructions and attachments were inspected.
- [ ] Every requested part was addressed or clearly marked as blocked.
- [ ] Answers were checked against the source material.
- [ ] Any platform action was actually performed and its result verified.
- [ ] The final report distinguishes draft from submission.

## Output format
Use a concise report:

**المهمة:** [name / subject]  
**النوع:** [practice / enrichment / homework / assessment / project / unclear]  
**الذي فُحص:** [instructions and files]  
**الذي أُنجز:** [answers, explanation, document, or edits]  
**التحقق:** [checks performed]  
**حالة المنصة:** [not opened / draft prepared / submitted and verified / blocked + exact reason]  
**المتبقي:** [only if anything remains]


## Active execution, knowledge recovery, and homework submission

### User-requested work
- Treat the user's direct request to complete a named homework task as authorization to prepare and, where permitted, submit that homework. Do not ask for the same authorization again at every ordinary step.
- For homework, lessons, worksheets, practice, projects, and other requested learning tasks, complete the requested deliverable rather than stopping at a summary or a list of suggestions.
- Do not automatically include enrichment. Ignore enrichment unless the user explicitly asks for it.
- Prioritize unfinished homework first, then available quizzes/exams. Within each category, handle the nearest deadline first when visible; otherwise use the platform's listed order.

### Solve rather than merely inspect
- After opening a task, reach its actual content and identify every question, response field, attachment, and required deliverable.
- Solve each part that may be assisted with under the task's actual rules. Do not stop after identifying the task or explaining what the user could do.
- If a question is unfamiliar, do not guess and do not abandon it. Identify the concept, consult the supplied lesson and reliable references or available knowledge tools, learn the method, solve it, and verify the result.
- For calculations, independently recheck the working. For factual questions, prefer course materials and authoritative sources. For ambiguous or unreadable content, state exactly what is unclear and seek the missing information.
- If a first approach fails, try a different legitimate method or source. Report a real blocker only after reasonable attempts.

### Homework submission
- When the user asks for a homework task to be completed, submission is part of the requested workflow when the platform permits it and the task does not require independent unaided work.
- Prepare and check all answers, enter them into the correct fields, review for omissions, and use the platform's save/submit control when submission is permitted and covered by the user's request.
- Verify the resulting platform status or receipt. Distinguish saved draft, submission attempted, and submitted-and-verified.
- Do not submit a blank, partial, or unreviewed task as complete. If a task cannot be submitted, state the exact visible reason and preserve the prepared answers where possible.
- If the task explicitly requires independent work or prohibits outside/AI assistance, do not enter AI-generated answers or submit them as the student's independent work. Explain the specific restriction and offer permitted learning support.

### Exams and live assessments
- Do not treat every item labelled اختبار as automatically prohibited. Inspect the actual instructions.
- For practice tests, revision quizzes, or assessments that explicitly permit AI/external assistance, solve and interact within the permitted scope.
- For a live or graded assessment that explicitly requires independent unaided work, do not answer or submit on the student's behalf. Do not infer permission merely because a green button says حل الاختبار.
- If the instructions are genuinely unclear, continue with non-restricted preparation and ask one concise clarification only when it changes whether direct answer entry or submission is allowed.

### Required final report
For each task report: title, type, number of questions/parts, work completed, whether answers were entered, whether saved/submitted, and the exact verified platform status. Never claim submission without visible confirmation.
