# Academic Model Diagrams

A skill for **Claude Code** and **Codex** that creates, refines, and audits publication-ready academic model diagrams. Chinese alias: 谷的模型结构图 / 论文模型结构图.

It focuses on thesis and paper figures where layout quality matters: model architecture diagrams, mechanism diagrams, example/process figures, algorithm frameworks, neural module diagrams, state-update loops, feedback paths, and DOCX/PDF-ready redraws.

## What It Helps With

- Turn paper method sections into clean model structure diagrams.
- Separate inputs, encoders, shared representations, heads, losses, outputs, and feedback paths.
- Keep arrows, labels, formulas, tensor stacks, and module boxes readable.
- Create example illustrations such as candidate ranking examples and knowledge-state update examples without unnecessary visual clutter.
- Draw cyclic feedback correctly, including bottom/outside return lanes for "latest response -> next history input" semantics.
- Audit generated figures for text-line overlaps and crowded technical labels.
- Produce SVG-first diagram skeletons that can be adapted for custom papers.
- **Hard rules sediment** (`references/user-hard-rules.md`): straight-line direct connections, no in-figure title or legend block, text must fit, mandatory `0/0/0` self-check on collisions.

## Installation

### Claude Code

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/answeristhe42/academic-model-diagrams.git ~/.claude/skills/academic-model-diagrams
```

On Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.claude\skills" | Out-Null
git clone https://github.com/answeristhe42/academic-model-diagrams.git "$HOME\.claude\skills\academic-model-diagrams"
```

### Codex

```powershell
New-Item -ItemType Directory -Force -Path "$env:CODEX_HOME\skills" | Out-Null
git clone https://github.com/answeristhe42/academic-model-diagrams.git "$env:CODEX_HOME\skills\academic-model-diagrams"
```

Or download the repository as a zip file and extract it to your skills directory.

Restart your client or start a new conversation after installation.

## Usage

Just ask in natural language — the skill auto-activates on figure-related requests:

```text
根据我的论文方法章节画一张模型结构图，要求 SVG + 高分辨率 PNG，并检查文字和箭头不要重叠。
```

```text
Audit this model figure for text/arrow overlap and suggest fixes.
```

```text
画一个知识状态更新示例图，反馈回写要从底部绕回历史输入，h_t 放在第 t 步更新后的输出箭头上。
```

In Codex, you can also explicitly trigger:

```text
$academic-model-diagrams ...
```

## Included Files

- `SKILL.md`: the skill instructions.
- `references/user-hard-rules.md`: **CRITICAL** — sediment from real thesis figure iterations (straight-line / no legend / text fits / 0/0/0 self-check).
- `references/style-standard.md`: detailed layout and quality standards.
- `references/model-structure-mode.md`: dense architecture and method-framework conventions.
- `references/example-illustration-mode.md`: concrete example-figure conventions.
- `references/state-feedback-loops.md`: recurrent state labels and feedback loop routing.
- `references/visual-qa-checklist.md`: no-overlap and arrow-semantics QA.
- `references/thesis-delivery.md`: versioned thesis handoff package guidance.
- `scripts/svg_architecture_template.py`: dependency-light SVG helper primitives and an example architecture diagram.
- `agents/openai.yaml`: optional interface metadata for Codex/OpenAI integrations.

## Helper Script

Generate the example SVG:

```powershell
python .\scripts\svg_architecture_template.py --example .\outputs\example.svg
```

The script has no third-party Python dependencies.

## License

MIT License. See `LICENSE`.
