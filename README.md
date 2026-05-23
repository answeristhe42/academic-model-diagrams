# Academic Model Diagrams

A Codex skill for creating, refining, and auditing publication-ready academic model diagrams. Chinese alias: 谷的模型结构图 / 论文模型结构图.

It focuses on thesis and paper figures where layout quality matters: model architecture diagrams, mechanism diagrams, example/process figures, algorithm frameworks, neural module diagrams, state-update loops, feedback paths, and DOCX/PDF-ready redraws.

## What It Helps With

- Turn paper method sections into clean model structure diagrams.
- Separate inputs, encoders, shared representations, heads, losses, outputs, and feedback paths.
- Keep arrows, labels, formulas, tensor stacks, and module boxes readable.
- Create example illustrations such as candidate ranking examples and knowledge-state update examples without unnecessary visual clutter.
- Draw cyclic feedback correctly, including bottom/outside return lanes for "latest response -> next history input" semantics.
- Audit generated figures for text-line overlaps and crowded technical labels.
- Produce SVG-first diagram skeletons that can be adapted for custom papers.

## Installation

Clone this repository into your Codex skills directory:

```powershell
New-Item -ItemType Directory -Force -Path "$env:CODEX_HOME\skills" | Out-Null
git clone https://github.com/answeristhe42/academic-model-diagrams.git "$env:CODEX_HOME\skills\academic-model-diagrams"
```

Or download the repository as a zip file and extract it to:

```text
%CODEX_HOME%\skills\academic-model-diagrams
```

Restart Codex or start a new conversation after installation.

## Usage

Ask Codex to use the skill:

```text
$academic-model-diagrams 根据我的论文方法章节画一张模型结构图，要求 SVG + 高分辨率 PNG，并检查文字和箭头不要重叠。
```

You can also ask for a figure audit:

```text
$academic-model-diagrams 检查这张模型图是否有文字、箭头、边框重叠，并给出修改建议。
```

For example/state diagrams:

```text
$academic-model-diagrams 画一个知识状态更新示例图，反馈回写要从底部绕回历史输入，h_t 放在第 t 步更新后的输出箭头上。
```

## Included Files

- `SKILL.md`: the Codex skill instructions.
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
