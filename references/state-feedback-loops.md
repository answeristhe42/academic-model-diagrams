# State Labels And Feedback Loops

Use this reference for recurrent/temporal diagrams, knowledge tracing figures, learning-loop figures, and any diagram with history, feedback, or next-window updates.

## Hidden State Placement

- `h_{t-1}` labels the state output after the `t-1` update and before the `t` update.
- `h_t` labels the state output after the `t` update and before the `t+1` update.
- `h_{t+1}` labels the state output after the `t+1` update and before the next update.
- Place the label close to the state-carrying arrow segment, normally above the horizontal arrow with enough vertical gap to avoid touching the line.
- Do not place `h_t` inside the update unit unless the paper explicitly defines the box as the state itself.

## Feedback Loop Semantics

Draw feedback only when its start and end are semantically clear.

- Start point: the observation, prediction result, loss, recommendation output, or user response that generates the feedback.
- End point: the next history input, state update entry, training objective, constraint module, or data store that consumes it.
- Label: short phrase beside the feedback lane, not on top of the dashed line.

## Bottom Return Lane Pattern

Use this pattern when "the latest response enters the next history window" or when the user expects feedback to loop back:

1. Exit downward from the latest observation/result box.
2. Route through a reserved bottom lane outside the main modules.
3. Return upward into the next-window history/input entry.
4. Put the explanatory label above the bottom lane or in a small white-backed tag.

This expresses a loop without making the line look like a decorative outer frame.

## When Not To Use A Rightward Feedback Box

Do not draw feedback as a normal rightward connection when the intended semantics are cyclic history update. A rightward "next input" box can look like an ordinary pipeline stage and hide the feedback nature.

## Spacing Rules

- Keep feedback lanes away from section labels such as "interaction input" or "knowledge state".
- Leave visible gaps between dashed arrows and all box borders except the intended entry/exit point.
- If the bottom lane becomes long, add only one short label; do not add multiple origin/target labels that clutter the lane.
- If a user flags one feedback ambiguity, re-audit all arrow starts, arrowheads, and labels in the figure.
