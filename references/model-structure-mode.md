# Model Structure Mode

Use this reference for architecture, method framework, training/inference, module, and mechanism diagrams.

## Layout Contract

- Start from the paper's actual modules, losses, variables, and data flow. Do not draw an impressive architecture that is not traceable to the text.
- Organize the figure into 3-5 stable lanes: input/history, feature or encoder layer, shared state/backbone, prediction/ranking heads, loss/output/feedback.
- Keep main flow visually dominant with solid dark arrows. Put auxiliary constraints, supervision, and feedback on separate dashed lanes.
- Prefer direct arrows. Do not add a dogleg when two boxes can connect with a straight segment.
- Align repeated modules on one grid. Equal roles should share size, fill, border width, and font scale.

## Visual Density

- Dense is acceptable only when it explains real method structure: parallel branches, tensor stacks, graph constraints, multiple heads, and objective terms.
- Use technical symbols when they are named in the paper: `h_t`, `Q_c(t,u)`, `G=(K,E)`, `L_rank`, `L_kt`, `TopK`.
- Give labels enough air. Move labels to open whitespace above/below arrows; never place them on the arrow shaft.
- If a figure becomes unreadable in a thesis page, split it into a main architecture figure plus a smaller submodule or example figure.

## State and Output Labels

- A state label belongs to the arrow segment that carries that state, not to the nearest empty whitespace.
- `h_t` is the output of the `t` update unit. Place it after that unit, on the arrow segment entering the next update unit.
- Prediction labels such as `\hat{y}_{t+1}` belong inside or directly under the prediction head that produces them.

## Failure Patterns To Avoid

- A label floating between two boxes without making the producing module clear.
- Main arrows that pass through boxes, section labels, or formulas.
- Repeated modules that drift vertically or use inconsistent sizes.
- Overdecorated tensor stacks that distract from the method.
