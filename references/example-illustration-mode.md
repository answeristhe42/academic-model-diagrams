# Example Illustration Mode

Use this reference for concrete examples, sample flows, candidate task lists, learner-state examples, and state transition illustrations.

## Core Principle

Example diagrams are not architecture diagrams. They should let the reader understand a concrete case in a few seconds: input sample -> decision/scoring/action -> output/result -> optional feedback.

## Recommended Objects

- Learner state cards with readable mastery bars, weak-point tags, or recent-history rows.
- Candidate task tables with 3-5 rows, highlighted selected rows, and short feature columns.
- Score bars or rank lists for recommendation examples.
- Time-step columns for state-update examples.
- Before/after panels for state changes.

## Visual Richness Rule

- Add a visual element only when it clarifies the example.
- Do not add icons, mini matrices, tensor stacks, or decorative feature blocks just to make the figure look richer.
- If a small component needs a long explanation, replace it with a table row, short label, or highlighted state.

## Readability Rules

- Use concrete labels over abstract labels where possible: "weak point", "tone review", "review interval: 3 rounds", "Top-k result".
- Keep formulas readable after insertion into Word. Formula text below 8 pt equivalent is too small.
- Keep each card/table cell within a fixed layout. Text must not touch grid lines or borders.
- Balance richness and order: if the figure feels sparse, add meaningful annotations; if it feels scattered, remove nonessential decoration first.

## Acceptance Test

Before delivery, answer these three questions from the figure alone:

1. What is the example input?
2. What decision or update happens?
3. What output or state change results?

If any answer requires guessing from the paper text, redraw the example more concretely.
