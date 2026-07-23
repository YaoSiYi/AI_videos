---
name: yuju-war-ai-short-director
description: Use whenever the user works on a Henan Yuju opera anti-Japanese-war AI short film, especially 《山河听见》, 豫剧抗战短片, 河南抗战短片, 杨靖宇精神回响, 戏班抗战故事, AI短片导演包, 角色设定图, 场景设定图, 分镜表, 音效剪辑表, AI视频生成批次, or consistency audits for these artifacts. This skill is the project-level director: it must route to screenplay-master and yuju-opera-style before creating, revising, or auditing outputs.
---

# Yuju War AI Short Director

## Purpose

Coordinate the full workflow for Henan Yuju opera anti-war AI short films such as 《山河听见》. This skill preserves story, character, Yuju style, cultural safety, and production consistency across scripts, shot lists, prompts, scene references, sound plans, and generation batches.

This is a coordinator skill. It does not replace:

- `screenplay-master` for short-film structure, character consistency, dialogue, and quality gates.
- `yuju-opera-style` for Henan Yuju vocal, movement, costume, music, visual language, and authenticity.
- `action-line-sketch` for later pose/action breakdown sheets when requested.

## Mandatory Start

Before doing any creative, revision, prompt, or audit task:

1. Read this skill.
2. Read `skills/screenplay-master/SKILL.md` and the relevant references it names.
3. Read `skills/yuju-opera-style/SKILL.md` and the relevant references it names.
4. Announce which skills are being used and why.
5. Only then inspect or edit project documents.

When the task involves action pose sheets, movement arrows, or frame-to-pose breakdowns, also use `action-line-sketch`.

## Project Mode

Treat 《山河听见》 as a 6-minute AI historical short film, not a paid vertical micro-drama. Use `screenplay-master` rules selectively:

- Adopt 4-6 minute arc structure, short dialogue, character consistency, and quality checks.
- Do not force the micro-drama limit of three scenes when the historical short needs more locations.
- Main version is 16:9 cinematic unless the user asks for 9:16; if making 9:16, apply vertical safe-zone constraints.

Treat Yuju as style-grounded and culturally specific:

- Use “河南豫剧风格化 / 豫剧启发” unless the user provides sources for faithful stage reconstruction.
- Do not assert exact banqiang, school, lineage, or historical performance details without sources.
- Avoid generic “Chinese opera” as the main style label; prefer `Henan Yuju opera`, `河南豫剧`, or `河南梆子风格`.

## Workflow

Use the pipeline in `references/pipeline.md` for document order and naming.
Use `references/consistency-gates.md` before finalizing any artifact.

Standard artifact order:

1. Standard story outline
2. Complete screenplay
3. AI short-film shot list
4. Character reference prompts
5. Scene reference prompts
6. Sound and edit rhythm table
7. AI video generation batch table
8. Consistency audit and revision notes

If the user asks to “continue,” infer the next missing artifact from the current `docs/` files and proceed through this order.

## Core Motifs To Preserve

Always track these across artifacts:

- Red spear-tassel water-sleeve clasp
- Tobacco pipe gun
- Henan Yuju vocal line as dignity and resistance
- Stage as battlefield
- Violence handled by black screen and sound, not spectacle
- Xiao Man as witness and inheritor
- Yang Jingyu as short spiritual echo, not a second protagonist
- Modern Queshan stage as inheritance, not propaganda montage

## Final Reporting

For every completed task, briefly state:

- Which skills were used.
- Which artifacts were created or revised.
- Any rules adopted or intentionally adapted.
- Verification performed, such as mirror/shot count, duration, placeholder scan, or motif check.

