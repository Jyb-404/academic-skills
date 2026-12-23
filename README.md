# Academic Writing Skills / 学术写作技能

Three Codex skills for drafting, revising and independently reviewing academic writing. This public copy contains the skill instructions, reference guides and two text-checking scripts from the 27 October 2026 release.

这三个 Codex 技能用于学术写作、修订和独立终审。此公开副本收录了 2026 年 10 月 27 日版本的技能指令、参考指南和两个文本检查脚本。

## Choose a skill / 选择技能

| Skill / 技能 | Use / 用途 |
| --- | --- |
| [academic-writing](academic-writing/SKILL.md) | Draft, revise, polish, diagnose, or check and correct writing. / 起草、修订、润色、诊断，或检查后直接修改。 |
| [academic-final-check](academic-final-check/SKILL.md) | Read-only review of a frozen candidate; reports findings without changing the artifact. / 只读审查冻结稿，报告问题，不改稿。 |
| [academic-workflow](academic-workflow/SKILL.md) | Explicitly requested writing/revision followed by a fresh independent audit; at most one repair and one new audit. / 明确要求写作或修订后独立终审时使用，最多一次修复和一次新的复审。 |

## Install locally / 本地安装

1. Select **Code → Download ZIP** on GitHub and extract the archive, or clone the public repository with `git clone https://github.com/Jyb-404/academic-skills.git`.

   在 GitHub 上选择 **Code → Download ZIP（下载压缩包）** 并解压，或用上面的命令克隆此公开仓库。
2. Copy the three complete skill folders into one supported skill directory: `~/.agents/skills/` for personal use, or `.agents/skills/` in the intended project for project use. Keep all three as siblings, including every `references/` and `scripts/` file. Do not copy only the three `SKILL.md` files.
   
   将三个完整技能文件夹复制到同一个技能目录：个人使用放在 `~/.agents/skills/`，项目使用放在目标项目的 `.agents/skills/`。三个目录必须同级，完整保留 `references/` 与 `scripts/`，不能只复制三个 `SKILL.md`。
3. If a same-name skill already exists, compare and back it up before deciding whether to replace it. Avoid installing duplicate copies in both personal and project locations; Codex does not merge same-name skills.
   
   如果已有同名技能，先比较并备份，再决定是否替换。避免同时在个人与项目目录重复安装；Codex 不会合并同名技能。
4. Check the skill selector after installation. Codex normally detects changes automatically; if the skills do not appear, restart it. Installing files does not verify that every workflow capability is available.
   
   安装后在技能选择器中检查。Codex 通常自动发现变更；若未出现，再重启。文件安装成功不代表所有流程能力都已验证。

Expected layout / 安装后的目录结构：

```text
.agents/skills/
├── academic-writing/
│   ├── SKILL.md
│   └── references/                 # six files / 六个文件
├── academic-final-check/
│   ├── SKILL.md
│   ├── references/                 # two files / 两个文件
│   └── scripts/                    # two files / 两个文件
└── academic-workflow/
    └── SKILL.md
```

Workflow dependency links resolve relative to its own `SKILL.md`, not the terminal's current directory. The resolved absolute paths are used when recording actual skill reads.

workflow 的依赖路径相对于其自身 `SKILL.md` 解析，不依赖终端当前目录；实际读取证据使用解析后的绝对路径。

Local discovery and invocation follow the [official OpenAI documentation](https://learn.chatgpt.com/docs/build-skills). This is a manually installed skill-folder package, not a published plugin or marketplace listing.

本地发现和调用方式参照 [OpenAI 官方说明](https://learn.chatgpt.com/docs/build-skills)。这是手动安装的技能目录包，不是已发布的插件或市场条目。

## Use / 使用

Mention the desired installed skill in the host's skill selector, or use its explicit skill syntax where supported, then supply the task and relevant materials. These examples illustrate requests; no example task or source data is bundled.

通过宿主的技能选择器选择技能，或使用宿主支持的显式技能语法，然后提供任务和相关材料。以下仅为请求示例，仓库不附带示例作业或资料。

**Writing / 写作**

> Use academic-writing to revise this draft against the supplied task, rubric and sources. Preserve supported analysis and necessary qualifications. Do not submit it.
>
> 使用 academic-writing，依据提供的题目、评分标准和资料修订这份稿件，保留有依据的分析与必要限定，不提交。

**Read-only final review / 只读终审**

> Use academic-final-check to review this frozen PDF and its existing page views against the original task and sources. Report findings without changing any file.
>
> 使用 academic-final-check，根据原始题目和资料检查这份冻结 PDF 及已有页面视图，只报告问题，不修改任何文件。

**Writing plus independent audit / 写作并独立终审**

> Use academic-workflow to revise this draft and then perform a fresh independent final audit. Supply the exact final artifact and unresolved findings. Do not submit it.
>
> 使用 academic-workflow 修订这份稿件，随后进行全新独立终审，交付最终准确版本和未解决问题，不提交。

Provide the current task, rubric where applicable, permitted sources, exact draft, word-count convention, relevant feedback and requested output format. File/visual review needs the actual file and accessible rendered pages. Missing evidence must be identified rather than invented.

提供当前题目、适用评分标准、允许使用的资料、准确稿件、字数口径、相关反馈及交付格式。文件或视觉审查需要实际文件及可读页面；缺少的依据应明确列出，不能补造。

## Requirements and boundaries / 环境条件与边界

- The workflow requires a verifiably fresh reviewer with no drafting history. It prefers `collaboration.spawn_agent` with `fork_turns="none"`; an equivalent mechanism needs evidence of isolation. If unavailable, report that independent review cannot be completed rather than relabelling self-review.
  
  workflow 需要可核实、没有起草历史的全新审查者；优先使用 `collaboration.spawn_agent` 且 `fork_turns="none"`，其他机制须能证明等价隔离。不可用时说明独立终审未完成，不能把自查改称独立终审。
- The two bundled text-inspection scripts use Python 3 and standard-library imports. They inspect text, not complete paper quality, visual layout, or AI authorship. Document-reading/rendering tools are provided by the host, not bundled here. Prepare required rendered views during writing; the auditor must not create them.
  
  两个文字检查脚本使用 Python 3 和标准库；它们不评判整篇论文质量、视觉版式或 AI 来源。文档读取与渲染工具由宿主提供，本仓库不附带。所需页面应在写作阶段准备，终审不能自行生成。
- English output defaults to Canadian English, including appropriate local wording, unless a more specific task requires otherwise. Preserve quotations and official names.
  
  英文输出默认加拿大英语，包括适用的当地用词；更具体的任务要求优先。引文与正式名称保持原样。
- File delivery includes checking accessible production residue. With editing authority, clean only confirmed unwanted items that can be removed safely, in a separate copy. Preserve required marks, body occurrences, evidence and qualifications. Do not force changes when no cleanup is needed. This does not certify removal of all hidden watermarks.
  
  文件交付包含可访问制作残留的检查。有编辑授权时，仅在副本中清理确认多余且可安全处理的项目；保留必要标记、正文同名词、证据与限定。无需清理就不强改，不保证移除所有隐藏水印。
- The auditor is read-only. Cleanup belongs to the writer and the existing workflow repair budget. Nothing in these skills authorizes submission, posting, email or upload.
  
  终审保持只读；清理属于 writer 和已有修复预算。技能不自动授权提交、发帖、邮件或上传。

## Distribution status / 分享状态

This snapshot preserves all 13 skill files from 27 October 2026. It does not sync with later changes. No new behavioural tests were run for this publication. No open-source licence has been added.

本仓库保留了 2026 年 10 月 27 日的全部 13 个技能文件，后续变更不会自动同步。此次公开发布没有重跑行为测试，也没有添加开源许可证。
