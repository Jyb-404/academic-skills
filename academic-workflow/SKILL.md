---
name: academic-workflow
description: >-
  Orchestrate academic writing or revision followed by a fresh independent final
  audit, with at most one repair and one new audit. Use ONLY for an explicit
  combined write/revise/fix AND independent/final/pre-submission-check workflow.
  Examples include "finish writing this and have it independently reviewed",
  "revise it and then run an independent final check", "take this through
  the entire process until it is ready to submit", or "write/revise this and
  then independently final-check it". Ordinary writing, revision, or check-and-fix
  requests use academic-writing. Pure final checks, submission audits, and
  do-not-edit requests use academic-final-check. A bare "check this" does not
  invoke this workflow.
---

# Academic Workflow

## Scope and routing

Run this workflow only when the user explicitly asks for writing or revision
followed by an independent final review. A request to take the work through the
entire process until it is ready to submit qualifies. It does not authorize submission.
Route ordinary drafting, rewriting and check-and-fix tasks to the writer and
review-only tasks to the auditor. For an ambiguous request such as `check this`,
follow the canonical writer's rules for editing authority without starting this workflow.
Do not replace, duplicate or modify the rules or files of either dependency.

### Canonical dependencies

- Writer — [academic-writing](../academic-writing/SKILL.md)
- Auditor — [academic-final-check](../academic-final-check/SKILL.md)

Install all three skill directories as siblings. Resolve each dependency path
relative to the directory containing this `SKILL.md`. Record the resolved absolute
paths on each invocation and use them to verify actual reads. Before invoking a
dependency, read its canonical `SKILL.md` and load only the references the task requires.
The writer returns control to the orchestrator after writing or revising.
The orchestrator starts a separate review task. The writer must never invoke or
simulate final-check, and final-check must never invoke the writer.

## Inputs and capabilities

1. Confirm the original assignment, rubric, applicable instructions, draft if any,
   original materials and any sources needed for evidence. If inputs conflict or
   are incomplete, follow the dependencies' input rules and ask for clarification.
   Never invent experiences, sources or requirements. When layout matters, have
   the writer prepare readable renderings of the actual document. The auditor
   must not create copies or render files for review.
2. Confirm that the runtime can create a truly fresh subtask with no inherited
   history and that the creation settings can be verified. Prefer
   `collaboration.spawn_agent` with an explicit `fork_turns="none"`. Another
   mechanism qualifies only with direct evidence that it excludes drafting and
   revision history. An ordinary fork, a skill switch in the same thread or an
   instruction to ignore earlier messages cannot establish isolation. Do not
   change models, settings or permissions to make the capability appear available.
   If isolation cannot be verified, stop and report that independent review is unavailable.

## Workflow and limits

Each assignment allows one initial writing pass, at most one repair and at most
two independent audits. Preserve completed counts while waiting for input across
turns. Restarting or switching subtasks never resets the limits.

Complete any authorized, targeted file cleanup during WRITE or the unused REPAIR
pass, before the corresponding FREEZE. The auditor remains read-only. A change
to content, properties or file structure after freezing requires a new freeze and
a new audit. Neither cleanup nor re-export grants an extra repair or resets the
counts. When the budget is exhausted, retain the current candidate and unresolved issues.

1. **WRITE** — Use the canonical academic-writing skill to draft or revise as
   requested. Follow its minimal-edit and on-demand reference rules. A low-risk
   reflection needs no extra thesis, APA formatting or citations. The writer's
   own checks count as writing, never as an independent audit.
2. **FREEZE 1** — Select one complete candidate. Record its scope and exact
   identity. For a file, record the absolute path and SHA-256. For inline text,
   record explicit boundaries and the exact UTF-8 text, plus SHA-256 when feasible.
   Do not polish or swap the candidate after freezing.
3. **AUDIT 1** — The orchestrator creates a fresh review subtask with no inherited
   history. Supply only the inputs allowed below and wait for completion. Keep
   the candidate unchanged throughout the audit.
4. **ASSESS 1** — Verify the reviewer's identity, canonical skill reads, first
   line of the final answer and compliance with the read-only boundary. If the
   work is ready within the checked scope, with no blockers or unverified required
   items, deliver it and stop. Optional preferences and checks outside scope do
   not require revision. Missing required evidence or an UNVERIFIED result cannot
   count as PASS. If the original materials cannot resolve the gap, stop and explain it.
5. **REPAIR ONCE** — For actionable substantive findings, return to the canonical
   writer for one repair. Supply only the findings, the exact frozen candidate,
   the original governing materials and the sources. Exclude reviewer reasoning
   and extra repair hints. Never have the auditor edit the work. Record any
   requirements that remain impossible to satisfy.
6. **FREEZE 2** — Freeze the single revised candidate and record its new identity.
   Any earlier PASS is invalid.
7. **AUDIT 2** — Create another fresh review subtask with no inherited history.
   Do not resume, reuse or follow up with the first auditor. Apply the same input
   restrictions to the current revision.
8. **STOP** — Verify the audit evidence again. On success, deliver the revision
   with a brief status. Otherwise return the current draft, unresolved findings
   and required items that remain unverified. No third audit or second repair is allowed.

## Inputs and evidence for each audit

Give the reviewer only the following items.

- The exact frozen candidate and existing renderings, where applicable.
- The original assignment, rubric, applicable instructions and necessary original
  sources and materials.
- A request for a read-only final audit specifying the canonical final-check path,
  scope and frozen identity. Require the auditor to read the canonical skill
  directly and report results according to its contract.

Exclude parent drafting or revision turns, hidden reasoning, writer self-assessments,
summaries and checklists, first-audit conclusions, expected answers, repair hints
and fault-injection labels. Use the student's original account of their experiences.
A writer's summary cannot replace it.

The reviewer must not supplement the inputs with parent or sibling conversations,
memory, session logs or earlier versions. Inspect only supplied inputs and required
dependencies. Never write, rewrite, edit, copy, render or upload the candidate.

For each review, retain the creation mechanism and child ID or path. Check the
available tool and session evidence for all of the following.

- Explicit fresh/no-history settings and no inherited parent drafting or revision turns.
- An actual read of the resolved canonical final-check `SKILL.md`.
- The reviewed version matches the frozen identity and is unchanged before and after review.
- No tool writes, rewrites or edits to the artifact during the audit.
- The first line of the `final_answer` body is exactly `Audit Context: INDEPENDENT — FRESH/NO-HISTORY`.

Separate commentary or progress messages are outside the final answer body.
No text may precede the required first line in that body. Check only tool and
session metadata and the visible review result. Never request or disclose hidden
reasoning. A reviewer's claim of independence alone is insufficient. If evidence
is missing or inconsistent, stop. Do not mark the audit as independently passed
or rewrite the first line to conceal a failure.

## Failure and delivery

If a fresh review task cannot be created after writing, retain the current
candidate and state that independent review was not completed. When the workflow
is available, do not ask the user to start a second task manually. Never silently
downgrade the review. Offer a self-check only as an option labelled exactly
`SELF-CHECK — NOT INDEPENDENT`. It cannot replace the promised independent audit.
Do not run it without authorization and claim that the workflow is complete.

Keep progress updates short. Deliver the exact final candidate, a concise audit
status for the scope checked and any required items still outstanding. Avoid
irrelevant report sections for simple tasks such as reflections. Any content
change after review invalidates that review. Do not automatically submit to
Canvas or any LMS, send email, upload coursework or change `config.toml` or `AGENTS.md`.
