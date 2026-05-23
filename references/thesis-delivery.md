# Thesis Delivery And Handoff

Use this reference when preparing figures for another thread, a thesis mainline, or a final replacement package.

## Output Format

- Produce both high-resolution PNG and editable SVG when possible.
- Keep filenames stable and descriptive: include chapter/figure number or a clear optional-example name.
- When revising an accepted package, create a new versioned folder rather than overwriting the old package.

## Package Structure

Recommended structure:

```text
batch_mainline_accept_YYYYMMDD_vNN/
  ready_replace/
  optional_examples/
  alternates/
```

- `ready_replace`: figures meant to replace current thesis figures.
- `optional_examples`: figures that the mainline can insert if the chapter needs more examples.
- `alternates`: variants kept for comparison, not default insertion.

## Handoff Notes

Always report:

- The new package folder path.
- The exact PNG/SVG paths that changed.
- What semantic issue was fixed.
- Whether the old package was preserved.
- Any remaining uncertainty that should be checked after Word insertion.

## Versioning Practice

- Use `vNN+1` for each materially revised package.
- Copy the previous package first, then replace only the changed files.
- Do not mix unrelated figure changes into the same version unless the user asked for a batch update.

## DOCX Integration Check

After insertion into a thesis document, inspect:

- Text readability at final page width.
- Figure height and whether it creates excessive blank space.
- Caption spacing.
- Whether SVG/PNG rendering changes line thickness or font clarity.
