# Academic Model Diagram Style Standard

## Layout

- Start with a grid. Reserve fixed lanes for:
  - title/section labels,
  - main module blocks,
  - supervision/constraint paths,
  - feedback paths,
  - captions or legends.
- Keep feedback paths in an outside lane. Do not route them through section titles or module labels.
- Align modules by centerline. If multiple heads share one representation, place them on the same baseline and connect with vertical arrows.
- Prefer wide, shallow architecture figures for Word thesis pages. Use a 16:9 or 12:7 canvas for full-width figures.
- Choose layout density by figure type:
  - Model structure diagrams may use layered module layouts with tensor stacks, branches, losses, and auxiliary paths.
  - Example illustrations should use concrete layouts such as time steps, tables, highlighted rows, progress bars, score bars, or before/after panels.
- Do not make example illustrations look complex by adding tiny visual components. Complexity must come from the example's meaning, not from decoration.

## Typography

- Use a CJK-capable sans font for Chinese labels and a serif/math font for formulas if using matplotlib.
- Section labels: 12-14 pt equivalent.
- Module titles: 10-12 pt equivalent.
- Formula text: 9-11 pt equivalent; never below 8 pt equivalent in the final rendered PNG.
- Use short labels. Put explanatory text in the paragraph, not inside the diagram.

## Color

Use a small semantic palette:

- Blue: input/history/state data.
- Green: candidate protocol, encoding, or shared representation.
- Orange: graph/structure/message passing/loss aggregation.
- Purple: prediction heads and final outputs.
- Red or muted red dashed line: supervision, constraints, auxiliary losses.
- Gray: containers, shared backbone, background group regions.

Keep fills light and borders dark. Avoid gradients and decorative shadows for thesis figures.

## Arrows

- Main flow: solid dark blue arrow.
- Supervision/constraints: dashed muted red arrow.
- Feedback: dashed muted blue/gray arrow in an outside lane.
- Keep a visible gap between arrowheads and box borders.
- Do not let arrow shafts touch or cross text. If a label describes an arrow, place it beside the arrow, not on the shaft.
- Use straight arrows by default. Use orthogonal routing only for feedback, bus lines, or crossing avoidance.
- Do not turn a feedback loop into a normal rightward pipeline unless the paper semantics really are a forward step. If feedback updates the next history window, use a reserved bottom or outside return lane.

## Technical Symbols

- Show tensor stacks for sequences, feature matrices, candidate sets, and embeddings.
- Show matrix grids for adjacency matrices or attention maps.
- Show formulas only when they identify a variable used in the text: `H_t`, `Q_c(t,u)`, `G=(K,E)`, `h_share`, losses, prediction heads.
- Do not overload a single box with more than 1 title plus 2 short lines.
- Place recurrent state labels on the arrow segment carrying that state. For example, `h_t` belongs after the `t` update unit, before the `t+1` unit.

## Model Structure vs Example Illustration

### Model Structure Diagrams

- Use module boxes, tensor stacks, matrices, branches, and loss heads when they correspond to actual method components.
- Keep layer labels and module labels consistent with the paper's terminology.
- Show enough architecture to explain data flow, shared representation, constraints, and objectives.
- Dense is acceptable if hierarchy and spacing are controlled.

### Example Illustrations

- Use concrete sample values and readable objects: a learner state card, candidate task table, highlighted row, score bar, top-k list, or state transition.
- Prefer visual encodings that can be read immediately: progress bars for mastery, table rows for candidates, colored highlights for weak points, short reasons for recommendations.
- Avoid unexplained mini-matrices, feature stacks, abstract operators, or icons. If a small component requires a caption to understand, it probably should be replaced by a table row or label.
- Keep the main story visible: input sample -> selection/scoring action -> output/result -> optional feedback.
- Balance is different from structure diagrams: example illustrations should feel rich but not architectural.

## No-Overlap QA Gate

Before delivery, inspect these zones at high zoom:

1. Section labels near feedback lines.
2. Arrow labels such as "training supervision" and "inference output".
3. Vertical arrows from a shared representation to heads.
4. Dashed supervision paths.
5. Arrow endpoints entering or leaving rounded boxes.
6. Legend placement.
7. Tensor-stack formulas under stacks.
8. Long Chinese labels inside narrow boxes.
9. Example-figure tables: header text, cell text, row highlights, and legends must not touch grid lines.
10. Example-figure progress bars and score bars: numeric labels must stay inside a safe lane and never cross a container border.
11. Feedback loops: start point, bottom/outside lane, label, and arrowhead must all be clear without reading the surrounding paragraph.

If any text touches or nearly touches a line, move the text or reroute the line. Do not accept "almost fine" for thesis figures.

## DOCX/PDF Insertion

- Prefer SVG if the target supports it; otherwise insert PNG at 300-450 dpi.
- Keep source PNG at least 3000 px wide for full-width thesis figures.
- After insertion, render the DOCX/PDF page and inspect the figure in page context.
- Re-check that text remains readable at the final displayed width.
