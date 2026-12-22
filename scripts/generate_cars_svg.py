import os
import random

COLS = 52
ROWS = 7
CELL = 14
GAP = 4
PAD_X = 24
PAD_Y = 24

WIDTH = PAD_X * 2 + COLS * (CELL + GAP)
HEIGHT = PAD_Y * 2 + ROWS * (CELL + GAP) + 28

PALETTE = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]

def car_sprite(color: str, accent: str = "#dbeafe") -> str:
    return f"""
      <rect x="2" y="5" width="24" height="6" rx="2" fill="{color}"/>
      <path d="M7 5 L10 1 H18 L21 5 Z" fill="{accent}"/>
      <circle cx="8" cy="11.5" r="2.5" fill="#0d1117" stroke="#e6edf3" stroke-width="1"/>
      <circle cx="20" cy="11.5" r="2.5" fill="#0d1117" stroke="#e6edf3" stroke-width="1"/>
    """

def build_svg(out_path: str) -> None:
    rng = random.Random(42)
    rects = []
    for c in range(COLS):
        for r in range(ROWS):
            level = rng.choices([0, 1, 2, 3, 4], weights=[35, 25, 20, 12, 8])[0]
            x = PAD_X + c * (CELL + GAP)
            y = PAD_Y + r * (CELL + GAP)
            rects.append(
                f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="3" fill="{PALETTE[level]}"/>'
            )

    lane1_y = PAD_Y + 1 * (CELL + GAP)
    lane2_y = PAD_Y + 4 * (CELL + GAP)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" role="img" aria-label="Animated cars over contribution grid">
  <style>
    .bg {{ fill: #0d1117; }}
    .lane {{ stroke: #30363d; stroke-dasharray: 6 6; stroke-width: 1.5; opacity: 0.65; }}
    .drive-right {{
      animation: driveRight 14s linear infinite;
    }}
    .drive-left {{
      animation: driveLeft 18s linear infinite;
    }}
    @keyframes driveRight {{
      0%   {{ transform: translateX(-40px); }}
      100% {{ transform: translateX({WIDTH + 40}px); }}
    }}
    @keyframes driveLeft {{
      0%   {{ transform: translateX({WIDTH + 40}px); }}
      100% {{ transform: translateX(-40px); }}
    }}
  </style>

  <rect class="bg" width="{WIDTH}" height="{HEIGHT}" rx="10"/>

  <g opacity="0.9">
    {"".join(rects)}
  </g>

  <line class="lane" x1="{PAD_X}" y1="{lane1_y + 13}" x2="{WIDTH - PAD_X}" y2="{lane1_y + 13}"/>
  <line class="lane" x1="{PAD_X}" y1="{lane2_y + 13}" x2="{WIDTH - PAD_X}" y2="{lane2_y + 13}"/>

  <g class="drive-right">
    <g transform="translate(0, {lane1_y})">{car_sprite("#f59e0b", "#fef3c7")}</g>
    <g transform="translate(-140, {lane1_y})">{car_sprite("#38bdf8", "#e0f2fe")}</g>
  </g>

  <g class="drive-left">
    <g transform="translate(0, {lane2_y})">{car_sprite("#f43f5e", "#ffe4e6")}</g>
    <g transform="translate(180, {lane2_y})">{car_sprite("#a3e635", "#ecfccb")}</g>
  </g>
</svg>
"""
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg.strip() + "\n")

if __name__ == "__main__":
    build_svg("output/cars-graph.svg")
