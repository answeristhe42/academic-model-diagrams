#!/usr/bin/env python3
"""Dependency-light SVG template for academic model architecture diagrams.

Run:
  python svg_architecture_template.py --example out.svg

This script is intentionally small. Adapt the primitives or generated SVG in a
project-specific script when the paper needs a custom architecture.
"""

from __future__ import annotations

import argparse
import html
from pathlib import Path


INK = "#1F2E3D"
MUTED = "#53677C"
LINE = "#2F5F8F"
BORDER = "#4E6478"
SUPERVISION = "#C85C5C"


def esc(value: str) -> str:
    return html.escape(value, quote=True)


class Svg:
    def __init__(self, width: int = 1600, height: int = 900) -> None:
        self.width = width
        self.height = height
        self.parts: list[str] = []
        self.defs()

    def defs(self) -> None:
        self.parts.append(
            """
<defs>
  <marker id="arrow-main" viewBox="0 0 10 10" refX="8.5" refY="5"
          markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M 0 0 L 10 5 L 0 10 z" fill="#2F5F8F"/>
  </marker>
  <marker id="arrow-supervision" viewBox="0 0 10 10" refX="8.5" refY="5"
          markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M 0 0 L 10 5 L 0 10 z" fill="#C85C5C"/>
  </marker>
</defs>
""".strip()
        )

    def text(
        self,
        x: float,
        y: float,
        value: str,
        size: int = 22,
        weight: str = "400",
        fill: str = INK,
        anchor: str = "middle",
    ) -> None:
        self.parts.append(
            f'<text x="{x}" y="{y}" text-anchor="{anchor}" '
            'font-family="Microsoft YaHei, SimHei, Arial, sans-serif" '
            f'font-size="{size}" font-weight="{weight}" fill="{fill}">{esc(value)}</text>'
        )

    def box(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        lines: list[str] | None = None,
        fill: str = "#E9F2FB",
    ) -> None:
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" ry="12" '
            f'fill="{fill}" stroke="{BORDER}" stroke-width="3"/>'
        )
        self.text(x + w / 2, y + h * 0.38, title, size=24, weight="700")
        for idx, line in enumerate(lines or []):
            self.text(x + w / 2, y + h * (0.62 + idx * 0.19), line, size=18, fill=MUTED)

    def arrow(self, x1: float, y1: float, x2: float, y2: float, dashed: bool = False) -> None:
        color = SUPERVISION if dashed else LINE
        marker = "arrow-supervision" if dashed else "arrow-main"
        dash = ' stroke-dasharray="10 8"' if dashed else ""
        self.parts.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
            f'stroke-width="4" marker-end="url(#{marker})"{dash}/>'
        )

    def poly_arrow(self, points: list[tuple[float, float]], dashed: bool = False) -> None:
        if len(points) < 2:
            return
        color = SUPERVISION if dashed else LINE
        marker = "arrow-supervision" if dashed else "arrow-main"
        dash = ' stroke-dasharray="10 8"' if dashed else ""
        data = " ".join(f"{x},{y}" for x, y in points)
        self.parts.append(
            f'<polyline points="{data}" fill="none" stroke="{color}" stroke-width="4" '
            f'marker-end="url(#{marker})"{dash}/>'
        )

    def stack(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str,
        formula: str,
        fill: str = "#CFE4F8",
        n: int = 5,
    ) -> None:
        for i in reversed(range(n)):
            dx = i * 7
            dy = i * -5
            self.parts.append(
                f'<rect x="{x + dx}" y="{y + dy}" width="{w}" height="{h}" '
                f'fill="{fill}" stroke="{BORDER}" stroke-width="2"/>'
            )
        self.text(x + w / 2 + 14, y - 34, label, size=22, weight="700")
        self.text(x + w / 2 + 14, y + h + 34, formula, size=22)

    def save(self, path: Path) -> None:
        body = "\n".join(self.parts)
        path.write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" '
            f'viewBox="0 0 {self.width} {self.height}">\n'
            f'<rect width="100%" height="100%" fill="white"/>\n{body}\n</svg>\n',
            encoding="utf-8",
        )


def example(path: Path) -> None:
    svg = Svg()
    svg.text(70, 70, "Inputs and Candidate Constraints", size=28, weight="700", anchor="start")
    svg.stack(115, 150, 70, 100, "History", "H_t")
    svg.box(300, 140, 180, 115, "Interaction Embedding", ["q_t, k_t, r_t", "Delta t, d_q"])
    svg.stack(600, 150, 70, 100, "Candidate Set", "Q_c(t,u)", fill="#CFE8DA")
    svg.box(785, 140, 190, 115, "Candidate Protocol", ["filter rules", "target reference"], fill="#E7F3EC")
    svg.arrow(210, 200, 285, 200)
    svg.arrow(485, 200, 590, 200)
    svg.arrow(700, 200, 775, 200)

    svg.text(70, 395, "Shared State Modeling", size=28, weight="700", anchor="start")
    svg.box(140, 440, 360, 130, "Temporal Sequence Encoder", ["embedding fusion -> GRU", "time gate -> h_t"], fill="#F3F6F9")
    svg.box(760, 440, 360, 130, "Local Graph Propagation", ["A_k, E_k", "message passing -> g_t"], fill="#F3F6F9")
    svg.arrow(390, 260, 320, 430)
    svg.arrow(880, 260, 940, 430)
    svg.box(340, 630, 760, 80, "Shared State Representation", ["[h_t; g_t; c_q] -> h_share"], fill="#DAE3EC")
    svg.arrow(320, 575, 560, 625)
    svg.arrow(940, 575, 850, 625)

    svg.text(70, 780, "Joint Training and Bridged Inference", size=28, weight="700", anchor="start")
    svg.box(230, 800, 170, 70, "KT Head", ["y_hat"], fill="#F0ECFA")
    svg.box(510, 800, 190, 70, "Ranking Head", ["s_t(u,q)"], fill="#F0ECFA")
    svg.box(810, 800, 190, 70, "Joint Loss", ["L_kt + L_rank"], fill="#FFF0D5")
    svg.arrow(315, 715, 315, 790)
    svg.arrow(605, 715, 605, 790)
    svg.arrow(705, 835, 800, 835)
    svg.text(1040, 755, "Place labels in whitespace; never on arrow shafts.", size=18, fill=MUTED, anchor="start")
    svg.save(path)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--example", type=Path, help="Write an example SVG to this path")
    args = parser.parse_args()
    if not args.example:
        parser.error("pass --example out.svg")
    args.example.parent.mkdir(parents=True, exist_ok=True)
    example(args.example)


if __name__ == "__main__":
    main()
