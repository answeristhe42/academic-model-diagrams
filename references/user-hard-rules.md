# User Hard Rules — Lessons from Real Thesis Figure Iterations

> These rules emerged from painful iterations on real thesis figures. Any subsequent figure must follow them — they are not negotiable.
>
> 这些规则是从真实论文图反复迭代中沉淀下来的硬约束，**画任何图都必须遵守**。

---

## 1. Straight Lines, Not Bent — 箭头能直达就不准拐弯

- When source/target rectangles are misaligned in y, **adjust one of them so they align**, instead of using `polyline` elbow connectors.
- Polyline is **only** allowed for:
  - Feedback dashed lines (must run in a dedicated outside lane)
  - Bridge lines that physically detour around main modules
- All other connections must be straight `<line>` elements.
- Wrong: representation layer 5 rows → state-modeling 5 rows, y misaligned, drawn as elbows. ❌
- Right: align state-modeling sub-blocks' y to representation row y, then draw straight horizontal lines. ✅

源/目标矩形 y 不对齐时，**调整其中一方让 y 对齐**，绝不准用 polyline 折角。
polyline 只允许：
- 反馈虚线（走专用外通道）
- 物理外通道桥接线（绕开主模块）
其他一切必须直线。

---

## 2. No Legend Block, No Explanation Paragraph — 删除图例区与说明区

- The figure must self-explain via **color coding + labels + section headers**.
- **Do not draw a "bottom legend" white container.**
- Do not put 3-4 lines of explanatory paragraphs inside the figure.
- Do not add "Key Innovation:" boxes in the figure.
- Color semantics, if needed, should be a single short `text_tag` adjacent to the relevant element.
- Long explanations belong in the docx body paragraphs, not the figure.

论文图本身要靠**颜色编码 + 标签 + 标题**自解释。
- **不要画"底部图例"**大白底框
- 不要在图内放 3-4 行文字说明、"本文核心创新点："这种段落
- 颜色含义如必要，靠紧贴元素的 1 行 `text_tag` 简短标记
- 长解释放 docx 正文，不进图

---

## 3. No In-Figure "Figure X.Y" Title or Subtitle — DOCX caption takes over

- DOCX inserts an automatic figure caption ("图 X.Y ...") below the inserted PNG/SVG.
- The figure itself **must not duplicate** this title.
- `build()` function **must not** emit `svg.text(..., "图 X.Y ...", size=28, weight="700")` document-level titles.
- Subtitles like "By 'input → embedding → ... → output' redrawn" are also not allowed.
- **Keep** small section labels inside the figure (e.g., "① Input", "② Encoder") — those are intra-figure navigation, not document-level titles.
- After removing the title, **resize CANVAS_H** so content shifts up; do not leave the ~120px reserved for the title.

docx 插入图片后会自动加图注 → 图内**不能再画一遍**。
- `build()` 开头**禁止**画 "图 X.Y ..." 标题和副标题
- **保留**列号 / 分组小标题（如"① 输入"）作为图内分区导航
- 删完标题后必须**重设 CANVAS_H**，把内容上提

---

## 4. Text Must Fit Inside Boxes — 文字必须进框

- Estimate before drawing: `nchar × size × 0.55 + 2 × padding ≤ box_width − 20px`.
- CJK characters count as 2 widths each (e.g., "知识追踪" = 4 × 2 = 8 char-widths).
- After writing text, **verify with the formula**, and immediately delete characters / shrink size / split into 2 lines if it overflows.
- For long formulas like `Rt(u) = [task₁, task₂, …, taskk]`, replace with a symbol form `Rt(u)` plus a short caption.
- Counter-example: `Rt(u) = [task₁, task₂, …, taskk]` at size=15 in a 200px-wide box → overflow ❌.

写文字前估算 `nchar × size × 0.55 + 12 ≤ 容器宽 - 20`。CJK 按 2 个宽度算。
超框就**当场删字、缩字号或拆两行**。

---

## 5. Same Failure Pattern Audit — 用户报一处，全图自查同类

- When the reviewer reports one detail (e.g., "line touches text here"), **scan the entire figure for the same failure pattern**.
- Do not patch only the spot that was named.
- This rule comes from real iteration history where the same line-touches-text issue kept showing up in different places after each "spot fix".

每次报一处问题，必须扫**全图同类元素**，不允许只修被点名那一处。

---

## 6. Three Hard Self-Check Metrics — 自查三项硬指标

Every figure must ship with a `check_fig.py` that verifies:

- **Line ⨯ module crossing: 0** (except legitimate entry/exit ports)
- **Line ⨯ text proximity: 0**
- **Module ⨯ module overlap: 0** (except parent-child nesting)

If any metric > 0, **the figure is not delivered** — keep iterating.

每张图必须配 `check_fig.py`，三项**强制全 0** 才允许交付。

---

## 7. Canvas Sized to Content — 画布贴合内容

- After deleting elements (legend, title, etc.), **always recompute CANVAS_H**.
- Content bottom edge + 60px padding = canvas height.
- Don't leave hundreds of pixels of empty whitespace at the bottom.

删元素后必须**重设 CANVAS_H**，内容最低边 + 60 px 留白即可。

---

## Visual Style Baseline (from Fig 2.1 v3 sediment)

- Canvas sized to content; no legend, no explanation block, no in-figure document title
- Font: Microsoft YaHei (CJK-capable)
- Palette: light blue input / light slate representation / light green state / light purple output / **light orange with red-orange accent for "our contribution"**
- Two-color arrows: dark blue main flow + red-orange "our work" connection
- Feedback: dashed gray-blue in a dedicated bottom lane
- Module corner radius `rx=12`, main arrow `sw=4`, sub arrow `sw=2`

## Known Failure Modes (sediment)

- `polyline` with multiple elbows tends to cross or get close to nearby text
- Tightly packed elements leave no clean route for auxiliary lines → labels start touching arrows
- Resolution: **realign element y first, then draw straight lines** — would rather rearrange layout than bend a line.

---

## Reusable SVG Skeleton Pattern

```python
class Svg:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.parts = []
        self._defs()  # arrow markers

    def text_tag(self, x, y, v, size, weight, fill, anchor, pad, bg, border):
        """Text with a white-rounded background — for labels that sit near arrows."""
        # ... render rect + text
```

See the parent project's `make_fig.py` examples (e.g., `2.1_KT基础模型承接/make_fig.py`) for a complete reference implementation.

A bundled `check_fig.py` template should:
1. Parse all `<rect>`, `<line>`, `<polyline>`, `<text>` elements from the SVG.
2. Run Liang-Barsky line-rectangle intersection for each (line, module) pair, allowing legitimate edge entry/exit.
3. Estimate text bounding boxes and check intersection with line segments (with a small slack).
4. Detect non-parent-child module overlaps.
5. Print a `=== Summary === crossings:N proximity:M overlaps:K` line.
