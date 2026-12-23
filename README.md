# Academic Writing Skills

Three Codex skills for drafting, revising and independently reviewing academic writing. This public copy contains the skill instructions, reference guides and two text-checking scripts from the 27 October 2026 release.

## Choose a skill

| Skill | Use |
| --- | --- |
| [academic-writing](academic-writing/SKILL.md) | Draft, revise, polish, diagnose, or check and correct writing. |
| [academic-final-check](academic-final-check/SKILL.md) | Read-only review of a frozen candidate. Reports findings without changing the artifact. |
| [academic-workflow](academic-workflow/SKILL.md) | Explicitly requested writing/revision followed by a fresh independent audit. At most one repair and one new audit. |

## Install locally

1. Select **Code → Download ZIP** on GitHub and extract the archive, or clone the public repository with `git clone https://github.com/Jyb-404/academic-skills.git`.

2. Copy the three complete skill folders into one supported skill directory. Use `~/.agents/skills/` for personal use, or `.agents/skills/` in the intended project for project use. Keep all three as siblings, including every `references/` and `scripts/` file. Do not copy only the three `SKILL.md` files.

3. If a same-name skill already exists, compare and back it up before deciding whether to replace it. Avoid installing duplicate copies in both personal and project locations. Codex does not merge same-name skills.

4. Check the skill selector after installation. Codex normally detects changes automatically. If the skills do not appear, restart it. Installing files does not verify that every workflow capability is available.

Expected directory structure

```text
.agents/skills/
├── academic-writing/
│   ├── SKILL.md
│   └── references/                 # six files
├── academic-final-check/
│   ├── SKILL.md
│   ├── references/                 # two files
│   └── scripts/                    # two files
└── academic-workflow/
    └── SKILL.md
```

The workflow resolves dependency links relative to its own `SKILL.md`. The resolved absolute paths are used when recording actual skill reads.

Local discovery and invocation follow the [official OpenAI documentation](https://learn.chatgpt.com/docs/build-skills). Install the skill folders manually.

## Use

Mention the desired installed skill in the host's skill selector, or use its explicit skill syntax where supported, then supply the task and relevant materials. These examples illustrate requests. No example task or source data is bundled.

**Writing**

> Use academic-writing to revise this draft against the supplied task, rubric and sources. Preserve supported analysis and necessary qualifications. Do not submit it.

**Read-only final review**

> Use academic-final-check to review this frozen PDF and its existing page views against the original task and sources. Report findings without changing any file.

**Writing plus independent audit**

> Use academic-workflow to revise this draft and then perform a fresh independent final audit. Supply the exact final artifact and unresolved findings. Do not submit it.

Provide the current task, rubric where applicable, permitted sources, exact draft, word-count convention, relevant feedback and requested output format. File/visual review needs the actual file and accessible rendered pages. Missing evidence must be identified rather than invented.

## Requirements and boundaries

- The workflow requires a verifiably fresh reviewer with no drafting history. It prefers `collaboration.spawn_agent` with `fork_turns="none"`. An equivalent mechanism needs evidence of isolation. If unavailable, report that independent review cannot be completed rather than relabelling self-review.

- The two bundled text-inspection scripts use Python 3 and standard-library imports. They inspect text only. They cannot assess the quality of an entire paper, review its layout or determine AI authorship. The host provides the tools for reading and rendering documents. Prepare required rendered views during writing. The auditor must not create them.

- English output defaults to Canadian English, including appropriate local wording, unless a more specific task requires otherwise. Preserve quotations and official names.

- File delivery includes checking accessible production residue. With editing authority, clean only confirmed unwanted items that can be removed safely, in a separate copy. Preserve required marks, body occurrences, evidence and qualifications. Do not force changes when no cleanup is needed. This does not certify removal of all hidden watermarks.

- The auditor is read-only. Cleanup belongs to the writer and the existing workflow repair budget. Nothing in these skills authorizes submission, posting, email or upload.

## Distribution status

This English edition is based on the 27 October 2026 package. The workflow instructions and examples have been translated into English. Later changes to the original skills do not sync automatically. This edition has not been behaviourally retested. No open-source licence has been added.
