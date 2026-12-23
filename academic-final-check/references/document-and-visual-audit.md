# Document and Visual Audit

Read this reference only for read-only file, DOCX/PDF, rendered-layout, or
deterministic text-inspection work on a frozen candidate.

## No-write boundary

Do not create a converted copy, preview file, screenshot file, extracted-text file,
temporary candidate, report file, or altered document. Do not save, export, rename,
replace, or delete the submission artifact. Use only already available read-only
views and streams that leave the candidate unchanged.

If obtaining a rendered view would require a persistent or temporary file, do not
perform that rendering in this skill. Mark the affected visual checks `UNVERIFIED`.
The existence of a DOCX or PDF does not prove that its pages were visually inspected.

## Candidate identity

Confirm the exact file, format, and scope under review. When useful and available,
record read-only metadata such as filename, byte size, page count, and checksum so
the audited artifact can be distinguished from later versions.

Any change to content, metadata that affects submission, references, layout, or file
structure invalidates the prior readiness conclusion. A new file or version requires
a new audit.

## Rendered-view rule

Only an actual rendered page, document preview, or equivalent visual representation
can support claims about:

- margins and page size;
- line and paragraph spacing;
- pagination, headers, footers, and page breaks;
- alignment and title-page placement;
- hanging indents and first-line indents;
- font face, size, emphasis, and visible italics;
- table, figure, caption, and list layout;
- clipping, overflow, widows/orphans, or other page-flow problems.

Plain text, source XML, a style name, parsed structure, accessibility text, or text
extraction alone cannot establish how these properties appear. Inspect every page
needed for the requested conclusion. When a view is missing, partial, low-resolution,
or ambiguous, mark the specific point `UNVERIFIED`.

For peer-review assignments, a visual criticism of the reviewed paper requires the
reviewed paper's rendered pages, not merely the completed peer-review text.

## File and content checks

Use nonvisual inspection only for properties it actually exposes, such as readable
text, file presence, exact filename, basic metadata, citation strings, reference
entries, or countable words. Do not infer visible italics, spacing, indentation, or
alignment from those representations.

Check that the visible artifact corresponds to the frozen candidate used in the
semantic audit. If identity cannot be established, report the mismatch or ambiguity
and withhold the affected conclusion.

Within the requested file-audit scope, inspect accessible page/background marks,
headers/footers, process/test labels, and relevant document properties against the
current delivery requirements. Distinguish an object's presence from evidence that
it is unwanted. Preserve the distinction between a background or header label and
the same wording in body text, quotations, required attribution, or necessary
qualifications. Evaluate invisible-character findings by their language or layout
purpose under the script guidance below; do not treat detection as a deletion order.

Ordinary author/software properties or a credential-related word in metadata do
not prove AI origin or a valid provenance signature. Do not assume anonymization
is required. A preview or zero scanner hits cannot certify absence of all marks;
structure-level removal cannot certify visual removal. If structure and the
available view differ, report what each establishes and mark the affected visual
conclusion `UNVERIFIED`. Unknown hidden/statistical watermark or signature status
is not automatically a submission defect; assess only the requested requirements.

Report confirmed delivery residue with its location and applicable requirement.
Do not clean it, create a copy, or perform a write-producing inspection; the
no-write boundary above applies even when cleanup appears trivial. Inseparable
marks or unavailable evidence remain specific limitations, not a claim of removal.

## Bundled read-only scripts

The scripts in `scripts/` inspect UTF-8 text and write only findings to standard
output. They do not change the input.

- `scripts/style_lint.py PATH` reads an existing UTF-8 text file. With `-`, it reads
  standard input. A high-severity match returns status 1; read or decode errors return
  status 2. Findings are editorial tripwires, not proof of a defect or AI authorship.
- `scripts/text_hygiene.py [PATH]` reads an existing UTF-8 file, or standard input
  when the path is omitted. It reports suspicious invisible/control characters. A
  finding returns status 1; a read or decode error returns status 2.

Use an existing readable text path only when that file already belongs to the audit
inputs. Otherwise stream already available text through standard input. Never
materialize text into a temporary file for either script.

Review every reported match in context. A clean result proves only that the script's
defined patterns were absent. Do not pursue a zero-match result, characterize the
scripts as AI detectors, or call their execution a semantic, citation, assignment,
or visual PASS.

If script access, a UTF-8 representation, or the complete intended text is
unavailable, state that the deterministic check was not performed. Do not substitute
a partial script run for full candidate coverage.

## Read-only report

For each requested document or visual property, state the evidence actually viewed,
the page or location inspected, and one status: `SUPPORTED`, `ISSUE`, or
`UNVERIFIED`. Separate semantic findings from visual findings and deterministic
script observations.

Do not embed or generate an altered artifact. The report may describe a detected
mismatch, but the frozen submission remains unchanged.
