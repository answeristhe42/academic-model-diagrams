# Visual QA Checklist

Use this checklist before delivering or packaging a figure.

## Whole-Figure Pass

- The figure has one clear reading order.
- Similar boxes align to a grid and share dimensions.
- Main flow, auxiliary flow, and feedback flow use distinct line styles.
- Legend and section labels sit outside active arrow lanes.
- Nothing important depends on decorative color alone.

## No-Overlap Pass

Inspect at high zoom, not only as a whole image:

- Arrow shafts do not cross text, formulas, legends, or borders.
- Arrowheads have a visible gap before box borders unless intentionally entering a box.
- Labels do not sit on top of solid or dashed lines.
- Dashed feedback paths do not run through section headings or explanatory text.
- Long Chinese labels fit inside their boxes with safe margins.
- Table text and row highlights do not touch grid lines.
- Formula labels remain readable after downscaling.

## Arrow Semantics Pass

For each arrow, state its meaning:

- What is the source?
- What is the target?
- Is the arrow direction correct?
- Could it be straight instead of bent?
- Is the label placed beside the line rather than on the line?

If an arrow has no clear semantic answer, delete or redraw it.

## User-Flagged Problem Rule

When the user flags one issue such as "line overlaps text" or "arrow start/end is unclear", audit the entire figure for the same failure pattern. Do not fix only the visible spot.

## Thesis Page Pass

- Prefer SVG for editable/vector insertion when supported.
- Keep PNG at least 3000 px wide for full-width thesis figures.
- Insert into the actual DOCX/PDF page and inspect at final display size.
- If fonts are small in the document even when the source PNG looks fine, enlarge the figure layout or switch to a vertical layout rather than shrinking text further.
