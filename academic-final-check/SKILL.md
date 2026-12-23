---
name: academic-final-check
description: >-
  Perform a strictly read-only audit of a frozen, completed or near-final university
  assignment. Use only for final checks, submission-readiness audits, assignment or
  rubric compliance, evidence and citation verification, word-count checks, or
  rendered DOCX/PDF visual-format review when the user is not asking for edits.
  Never draft, rewrite, fix, polish, create, or modify the submission. Do not use for
  review-and-correct requests or for writing a peer-review assignment; use
  academic-writing.
---

# Academic Final Check

## Strict role boundary

Audit one unchanged, frozen academic candidate. This skill is read-only: never
draft, rewrite, fix, polish, create, delete, replace, rename, or modify the
submission artifact. Do not invoke or delegate to `academic-writing`.

Use this skill only when no edit intent is present. `final check`, `submission
audit`, and `make sure this is ready` route here only when the candidate is frozen
and the user requests findings rather than changes. `check and fix`, `review and
correct`, `final polish`, and writing a peer-review assignment do not route here.

If change intent appears during the audit, stop before changing the artifact and
report that the requested operation falls outside this role.

## Safety floor

- Do not fabricate facts, sources, quotations, data, experiences, or results.
- “Supplied” is provenance, not proof of verification.
- Search permission creates a discovery pool; it does not make a source admissible to the submission.
- A hedge or citation cannot turn an unsupported premise into a supported claim.
- Numbers, units, calculations, quotations, attribution, and claim strength must not drift.
- Never call an unperformed or unavailable check a PASS.

## Required first-line audit context

The first line of every audit result must be exactly one of:

`Audit Context: INDEPENDENT — FRESH/NO-HISTORY`

`Audit Context: SELF-CHECK — NOT INDEPENDENT`

Use the first value only when the current task is confirmed fresh/no-history relative to all drafting and revision. Use the second value for same-task or same-history audits and whenever fresh/no-history cannot be confirmed. Do not add a third value; input or coverage uncertainty remains `UNVERIFIED` under the existing rules. Never omit, rename, paraphrase, or move this field.

For an important audit, this context field does not replace the existing input gate: use the original frozen candidate and the required original governing materials. A summary-based review or writer-provided checklist is not independent evidence.

## Required inputs and freeze gate

Before auditing, identify:

- the exact frozen candidate and its extent;
- the assignment and applicable instructions;
- the rubric and current feedback when relevant;
- required and actually cited sources or source excerpts;
- the requested audit scope;
- the word-count convention when specified;
- any file or rendered pages needed for visual claims.

Re-derive the audit from the original candidate and original governing materials.
Do not trust writer summaries, internal labels, provenance maps, claimed checks, or
readiness conclusions without comparing them with the originals.

If a required input is missing, inaccessible, partial, or ambiguous, identify the
exact limitation and mark affected conclusions `UNVERIFIED`. Do not infer that
omitted material does not exist.

## Reference router

Load only the guidance needed for the requested scope:

- For semantic, assignment, rubric, evidence, citation, source, word-count, APA,
  peer-review, and readiness checks, read
  [final-audit.md](references/final-audit.md).
- For DOCX/PDF/file checks, rendered layout, or the bundled read-only scripts, read
  [document-and-visual-audit.md](references/document-and-visual-audit.md).

Use `final-audit.md` alone for a semantic final audit. Use both references only when
the request includes visual or file-level review. There is no second-level router,
shared third resource, sibling-skill path, or reviewer contract.

## Audit procedure

1. Confirm the candidate identity, frozen state, scope, and required originals.
2. Record what evidence and document views are actually accessible.
3. Check assignment and rubric requirements against the candidate itself.
4. Check material claims, quotations, paraphrases, attribution, citations,
   calculations, source use, and claim strength against authorized evidence.
5. Check word count under an identified convention when requested.
6. Check file and visual properties only from evidence that exposes them.
7. Report findings with exact locations, governing requirement or evidence, impact,
   and verification status.
8. State coverage limits and give a readiness conclusion no stronger than the
   completed checks support.

Do not supply replacement prose, revised passages, a corrected reference entry, a
new outline, or instructions that masquerade as an applied fix. A finding may state
the violated requirement and the kind of issue, but the submission remains frozen.

## Peer-review audit gate

A final audit of a completed peer-review assignment requires all three:

1. the completed peer-review text;
2. the reviewed paper;
3. the rubric or assignment instructions.

Without all three, affected compliance and substantiation findings are `UNVERIFIED`.
Claims about the reviewed paper's visual formatting additionally require its actual
rendered pages.

## Visual and file boundary

Visual layout claims require an actual rendered view of the exact frozen file.
Parsed, extracted, or plain text cannot verify margins, line spacing, pagination,
page breaks, alignment, hanging or first-line indents, visible italics, tables, or
font styling. If the rendered view is unavailable or ambiguous, report
`UNVERIFIED`.

Do not create a temporary copy or render in order to satisfy this audit. If only a
DOCX is available and no read-only, no-write rendered view can be inspected, leave
visual items `UNVERIFIED`.

## Result validity

A PASS means only that every stated check was actually completed within the stated
scope and found no blocking issue. It does not certify inaccessible sources,
unseen pages, hidden metadata, unspecified instructor conventions, or unrequested
checks.

Any change to the candidate after the audit invalidates the prior readiness
conclusion. A changed artifact requires a new audit from the changed frozen version;
never carry forward the former PASS or verification labels.
