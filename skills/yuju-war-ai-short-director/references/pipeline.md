# Pipeline

Use this file when deciding what to create next, how to name outputs, or how to route revisions.

## Output Naming

Use `docs/山河听见_<artifact>_vN.md` for this project unless the user asks otherwise.

Recommended artifact names:

| Order | Artifact | File name |
|---:|---|---|
| 1 | Standard story outline | `docs/山河听见_标准剧本大纲_v1.md` |
| 2 | Complete screenplay | `docs/山河听见_完整剧本正文_v1.md` |
| 3 | AI shot list | `docs/山河听见_AI短片分镜表_v1.md` |
| 4 | Character reference prompts | `docs/山河听见_角色设定图提示词_v1.md` |
| 5 | Scene reference prompts | `docs/山河听见_场景设定图提示词_v1.md` |
| 6 | Sound/edit rhythm | `docs/山河听见_音效与剪辑节奏表_v1.md` |
| 7 | AI generation batches | `docs/山河听见_AI视频生成批次表_v1.md` |
| 8 | Consistency audit | `docs/山河听见_Skill一致性审计与修订建议_v1.md` |

## Routing

Before creating or revising:

| Task | Required skills/references |
|---|---|
| Story outline, screenplay, dialogue, beat structure | `screenplay-master`, short-format, character, dialogue, format, quality references |
| Yuju singing, movement, water sleeves, percussion, costume, stage visuals | `yuju-opera-style`, vocal, movement, music, roles-costume, visual-language, safety-authenticity references |
| Action pose diagrams or movement arrows | Use `yuju-opera-style` first, then `action-line-sketch` |
| Generation batches | Use this skill, then read storyboard, character prompts, scene prompts, and sound table |
| Audit | Use this skill plus both companion skills, then run consistency gates |

## Continue Logic

When the user says “继续” or “下一步”:

1. List `docs/` mentally from current context or inspect it.
2. Find the first missing artifact in the standard order.
3. If all standard artifacts exist, create or update an audit, generation batch, or revision pass based on the newest need.
4. Do not invent a new branch of deliverables unless the user asks.

## Revision Policy

When revising existing docs:

- Preserve the established story unless the user asks for plot changes.
- Prefer small normalization edits over wholesale rewrites.
- Keep original file names for V1 unless a larger conceptual change justifies V2.
- Add a brief audit note when a rule is intentionally adapted rather than followed literally.

