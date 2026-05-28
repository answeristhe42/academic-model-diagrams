---
name: academic-model-diagrams
description: "Create, refine, or audit publication-ready academic model architecture diagrams, mechanism diagrams, example illustrations, feedback-loop figures, and thesis figures. Chinese aliases: 谷的模型结构图, 论文模型结构图. Use when the user asks for complex paper figures, model structure diagrams, algorithm framework diagrams, neural/network/module diagrams, knowledge tracing or recommendation figures, thesis chapter figure redraws, example diagrams, state-update diagrams, feedback-loop diagrams, or visual QA where arrows, labels, formulas, tensor stacks, training/inference paths, and DOCX/PDF insertion quality matter."
---

# Academic Model Diagrams

## Purpose

Use this skill to turn paper content into clean academic diagrams: model architecture figures, mechanism figures, example/process figures, state-update illustrations, recommendation examples, and thesis-ready redraws. The goal is not decoration; it is a readable technical figure that preserves the paper's logic and survives insertion into DOCX/PDF.

## Core Workflow

1. Read the paper context before drawing.
   - Extract the target figure caption, nearby paragraphs, equations, symbols, and module names.
   - Identify whether the figure is an architecture diagram, mechanism submodule, experimental process, example illustration, or evaluation pipeline.
   - If comparing with a sample paper, inspect its figure structure, not just its colors.
   - Split the task into one of two modes before choosing visual density:
     - **Model structure mode**: architecture, module, mechanism, training/inference, and framework diagrams. These may be information-dense if every module is traceable to the method.
     - **Example illustration mode**: concrete examples, sample flows, candidate lists, state transitions, or teaching illustrations. These must prioritize immediate readability over architectural completeness.

2. Plan the diagram as lanes before drawing.
   - Use 3-5 horizontal or vertical layers: inputs, encoders/modules, shared representation, losses/heads, outputs/feedback.
   - Reserve explicit lanes for main flow, auxiliary/constraint paths, feedback loops, labels/legend, and outer margins.
   - Separate main information flow from constraints, supervision, auxiliary losses, feedback, and inference.
   - Prefer straight arrows. Use orthogonal arrows only when they avoid crossing or express a feedback loop.

3. Draw deterministically.
   - Prefer vector-style construction with rectangles, rounded boxes, tensor stacks, matrix grids, arrows, and text labels.
   - Output both a high-resolution PNG and an editable/vector SVG whenever possible.
   - Keep the palette restrained and academic: light fills, dark borders, one line color for main flow, one dashed color for supervision/constraints, and one dashed muted lane for feedback.

4. Run the no-overlap quality gate.
   - Text, formulas, labels, arrows, dashed lines, and box borders must not overlap.
   - Labels must not sit on arrow shafts. Move labels beside arrows or into clear whitespace.
   - Arrow shafts must not touch or run through boxes except at intentional entry/exit points.
   - Leave visible gaps between arrowheads and box borders.
   - Inspect the actual rendered PNG at high zoom. For thesis work, inspect again after insertion into the DOCX/PDF page.
   - If one issue is flagged, audit the whole figure for the same failure mode.

5. Iterate until clean.
   - Prefer moving labels, widening lanes, rerouting arrows, or enlarging the canvas over shrinking text.
   - If a figure becomes too dense for Word insertion, switch orientation, split the figure, or simplify nonessential elements.
   - When packaging for another thread or thesis mainline, create a new versioned output folder instead of overwriting an accepted package.

## Hard Design Rules

- Never place text directly on a line, arrow shaft, dashed path, or border.
- Never let feedback loops pass close to section labels; reserve an outside or bottom lane for feedback.
- Never use unnecessary doglegs. If two modules can connect directly without crossing, use a straight arrow.
- Keep repeated modules aligned to a grid. Similar boxes should share width, height, border style, and font sizes.
- Make formulas and symbols readable after downscaling to thesis width. If a symbol is important enough to show, it must be legible.
- Avoid dense decorative effects: no gradients, shadows, blobs, or ornamental icons unless the paper figure genuinely needs them.
- Do not invent technical components. Every module, loss, variable, or arrow semantics should be traceable to the paper text.
- Do not apply the same density standard to model structure diagrams and example illustrations. A structure diagram can show modules; an example diagram must show a concrete instance clearly.
- For example illustrations, never add a miniature matrix, tensor stack, icon, or visual token unless the reader can tell what it means without reading a long explanation.
- Feedback loops must have clear semantic start and end points. If feedback means "latest answer returns to the next history window", draw it as an outside/bottom return lane, not as a vague decorative frame or a normal rightward flow.
- State labels such as `h_t` belong on the output state arrow after the update unit that produces them. Do not float them between modules where the producer is ambiguous.

## Figure Pattern Selection

- Overall architecture: Use module layers, tensor stacks, shared state, multiple heads, and separate train/inference paths.
- Submodule mechanism: Show tensor reshape, convolution/attention/message passing, pooling/gating, residual/concat, and final vector.
- Example figure: Show a concrete sample, state transition, candidate list, and output explanation.
- Experiment/evaluation pipeline: Show dataset split, protocol, baselines, metrics, ablation, and evidence boundary.
- Feedback/state figure: Show the current interaction, state update, prediction, and feedback return path with explicit start/end points.

## Subskill References

Load only the reference relevant to the current task:

- **CRITICAL — read FIRST for thesis figures:** `references/user-hard-rules.md` — straight-line direct connections / no legend block / no in-figure title / text must fit / self-check 0/0/0
- For dense architecture/framework figures, read `references/model-structure-mode.md`.
- For concrete examples such as candidate ranking or state update examples, read `references/example-illustration-mode.md`.
- For recurrent state labels, feedback loops, and return paths, read `references/state-feedback-loops.md`.
- For final visual QA and overlap auditing, read `references/visual-qa-checklist.md`.
- For DOCX/PDF thesis delivery and handoff packages, read `references/thesis-delivery.md`.
- For general style defaults, read `references/style-standard.md`.

## Mode-Specific Standards

### Model Structure Mode

Use this mode for figures such as "model architecture", "module structure", "mechanism", "framework", "training objective", or "inference pipeline".

- Accept higher complexity when it improves method traceability: parallel branches, stacked tensors, multiple heads, losses, graph constraints, and train/inference paths are appropriate.
- Organize complexity into clear layers: input, embedding/encoder, shared state, graph/constraint module, prediction/ranking heads, losses/outputs.
- Prefer technical labels that match the paper: `h_t`, `Q_c(t,u)`, `G=(K,E)`, `L_rank`, `L_kt`, `TopK`.
- Use visual hierarchy to distinguish backbone, auxiliary constraints, and feedback; do not flatten all modules into equal boxes.
- A good structure diagram may be dense, but it must still pass the no-overlap gate and every arrow must have a defined role.

### Example Illustration Mode

Use this mode for figures such as "example", "case illustration", "candidate ranking example", "state update example", or textbook-style explanatory images.

- Start from a concrete instance, not abstract modules: a learner state, a short interaction sequence, a candidate table, a few ranked tasks, or a small before/after state change.
- Keep the reader's path simple: normally 3-4 columns or time steps are enough. Use tables, progress bars, highlighted rows, and result lists before using tensors or module blocks.
- Add visual richness only when it clarifies the example: highlight weak-point rows, show a mastery bar, show candidate score bars, or attach short output reasons.
- Avoid architecture-like clutter: do not add decorative feature stacks, tiny matrices, operators, or icons just to make the figure look complex.
- Keep text more concrete than in structure diagrams. Prefer labels such as "tone review", "weak points", "review interval: 3 rounds", and "Top-k results" over unexplained abstract labels.
- If a simplified example feels too plain, add meaningful annotations or highlight states; do not add ungrounded components.
- The success test is: after 5 seconds, the reader should know what the example input is, what decision is made, and what output changes.

## Bundled Helper

Use `scripts/svg_architecture_template.py` when a dependency-light SVG skeleton is enough. It provides reusable primitives for boxes, tensor stacks, matrix grids, arrows, labels, and an example academic architecture diagram. For complex math rendering or DOCX insertion, adapt the local project's existing matplotlib/docx tooling instead.
