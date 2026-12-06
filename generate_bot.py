from pathlib import Path

WIDTH, HEIGHT = 300, 360
NAME = ""                 # text on the body: "" = empty, "AIBI" = original branding
BOB_PX = 10               # how far the head moves up/down (unchanged)
BOB_DURATION = 2          # seconds per head bob cycle (unchanged)
TOTAL = 12                # seconds for one full loop of the whole animation
EASE = "0.42 0 0.58 1"    # smooth ease-in-out used for every segment
OUTPUT = Path("assets/amruth-bot.svg")

# Timeline in seconds inside the 12 second loop
RAISE_START = 4.2         # arm starts rising
WAVE_START = 4.8          # hand reaches up and starts waving
ARM_DOWN = 6.2            # last wave finishes, arm starts returning
BUBBLE_IN = 4.0           # "Hi!" bubble pops in
BUBBLE_OUT = 7.2          # bubble shrinks away
SMILE_IN = 8.0            # smile draws in
SMILE_OUT = 9.4           # smile starts fading out
BLINK_1 = 2.6             # first blink
BLINK_2 = 11.2            # second blink
EASE_TILT_ON = 5.0        # head tilts toward the wave
EASE_TILT_OFF = 6.9       # head returns upright
EXCITED_START = 4.0       # eyes get bigger and brighter during the greeting
EXCITED_END = 6.1
CURIOUS_START = 9.6       # eyes squint and tilt into a curious look
CURIOUS_END = 10.9


def frames(points, spline=True):
    """Convert [(second, value), ...] into SMIL keyTimes/values (and keySplines).
    The first point must be at 0 and the last at TOTAL, with increasing times."""
    key_times = ";".join(f"{t / TOTAL:.4f}" for t, _ in points)
    values = ";".join(v for _, v in points)
    attrs = f'keyTimes="{key_times}" values="{values}"'
    if spline:
        splines = ";".join([EASE] * (len(points) - 1))
        attrs += f' calcMode="spline" keySplines="{splines}"'
    return attrs


def animate(attr, points, spline=True):
    return (f'<animate attributeName="{attr}" {frames(points, spline)} '
            f'dur="{TOTAL}s" repeatCount="indefinite"/>')


def animate_transform(kind, points, spline=True):
    return (f'<animateTransform attributeName="transform" type="{kind}" '
            f'{frames(points, spline)} dur="{TOTAL}s" repeatCount="indefinite"/>')


def rot(angle, cx, cy):
    """Rotation value for SMIL: angle in degrees around a pivot point."""
    return f"{angle} {cx} {cy}"


# ---- Animation keyframes ----
FLOAT = [(0, "0 0"), (6, "0 -4"), (12, "0 0")]
SHADOW_OPACITY = [(0, "0.10"), (6, "0.06"), (12, "0.10")]
LEFT_ARM_SWAY = [(0, rot(2, 87, 230)), (6, rot(-2, 87, 230)), (12, rot(2, 87, 230))]

RIGHT_ARM = [
    (0, rot(0, 213, 230)),
    (RAISE_START, rot(0, 213, 230)),
    (WAVE_START, rot(-150, 213, 230)),
    (5.15, rot(-132, 213, 230)),
    (5.50, rot(-150, 213, 230)),
    (5.85, rot(-132, 213, 230)),
    (ARM_DOWN, rot(-150, 213, 230)),
    (6.9, rot(0, 213, 230)),
    (12, rot(0, 213, 230)),
]

HEAD_TILT = [
    (0, rot(0, 150, 120)),
    (4.2, rot(0, 150, 120)),
    (EASE_TILT_ON, rot(-4, 150, 120)),
    (ARM_DOWN, rot(-4, 150, 120)),
    (EASE_TILT_OFF, rot(0, 150, 120)),
    (12, rot(0, 150, 120)),
]

BUBBLE_SCALE = [
    (0, "0"),
    (BUBBLE_IN, "0"),
    (4.3, "1.12"),
    (4.5, "1"),
    (BUBBLE_OUT, "1"),
    (7.6, "0"),
    (12, "0"),
]

EYE_SCALE = [
    (0, "1 1"),
    (BLINK_1, "1 1"),
    (BLINK_1 + 0.12, "1 0.12"),
    (BLINK_1 + 0.24, "1 1"),
    (EXCITED_START, "1 1"),
    (4.4, "1.12 1.12"),
    (EXCITED_END - 0.5, "1.12 1.12"),
    (EXCITED_END, "1 1"),
    (CURIOUS_START, "1 1"),
    (9.9, "0.8 1.08"),
    (CURIOUS_END - 0.3, "0.8 1.08"),
    (CURIOUS_END, "1 1"),
    (BLINK_2, "1 1"),
    (BLINK_2 + 0.12, "1 0.12"),
    (BLINK_2 + 0.24, "1 1"),
    (12, "1 1"),
]

SMILE_OPACITY = [
    (0, "0"),
    (SMILE_IN - 0.1, "0"),
    (SMILE_IN, "1"),
    (SMILE_OUT, "1"),
    (SMILE_OUT + 0.5, "0"),
    (12, "0"),
]
SMILE_DRAW = [
    (0, "100"),
    (SMILE_IN, "100"),
    (SMILE_IN + 0.6, "0"),
    (12, "0"),
]


def eye(cx):
    """One rounded green eye centered at (cx, 122). Scaling happens around its center."""
    return f'''<g transform="translate({cx} 122)">
        <g>
          {animate_transform("scale", EYE_SCALE)}
          <rect x="-7" y="-14" width="14" height="28" rx="7" fill="#6fe83a"/>
          <circle cx="-2.5" cy="-7" r="2" fill="#ffffff" opacity="0.6"/>
        </g>
      </g>'''


def build_svg() -> str:
    label = (f'<text x="150" y="300" text-anchor="middle" font-family="Arial, sans-serif" '
             f'font-size="14" font-weight="bold" fill="#aeb2bf" letter-spacing="2">{NAME}</text>'
             if NAME else "")

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" role="img" aria-label="Animated robot companion">
  <defs>
    <linearGradient id="shell" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffffff"/>
      <stop offset="1" stop-color="#e4e7ee"/>
    </linearGradient>
    <linearGradient id="screen" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#2a2e38"/>
      <stop offset="1" stop-color="#101216"/>
    </linearGradient>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity="0.15"/>
    </filter>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="2.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <!-- Floor shadow: gets lighter as the robot floats up -->
  <ellipse cx="150" cy="335" rx="70" ry="10" fill="#000">
    {animate("opacity", SHADOW_OPACITY)}
  </ellipse>

  <!-- Whole robot floats gently -->
  <g>
    {animate_transform("translate", FLOAT)}

    <!-- Body -->
    <g filter="url(#shadow)">
      <rect x="90" y="190" width="120" height="130" rx="34" fill="url(#shell)" stroke="#b8bcc8" stroke-width="3"/>
    </g>
    <path d="M100 215 Q150 225 200 215" fill="none" stroke="#d6d9e2" stroke-width="3" stroke-linecap="round"/>
    <path d="M102 206 Q106 198 118 196" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.9"/>

    <!-- Neck -->
    <rect x="140" y="160" width="20" height="40" rx="6" fill="#c9ccd6"/>

    <!-- Left arm: gentle idle sway -->
    <g>
      {animate_transform("rotate", LEFT_ARM_SWAY)}
      <rect x="76" y="225" width="22" height="60" rx="11" fill="#e3e5ec" stroke="#b8bcc8" stroke-width="2"/>
    </g>

    <!-- Right arm: rises from the shoulder and waves -->
    <g>
      {animate_transform("rotate", RIGHT_ARM)}
      <rect x="202" y="225" width="22" height="60" rx="11" fill="#e3e5ec" stroke="#b8bcc8" stroke-width="2"/>
    </g>

    {label}

    <!-- Head bob (original motion, unchanged) -->
    <g>
      <animateTransform attributeName="transform" type="translate"
        values="0 0; 0 -{BOB_PX}; 0 0" keyTimes="0; 0.5; 1" dur="{BOB_DURATION}s"
        repeatCount="indefinite" calcMode="spline" keySplines="{EASE}; {EASE}"/>

      <!-- Head tilt during the greeting -->
      <g>
        {animate_transform("rotate", HEAD_TILT)}

        <!-- Head shell -->
        <g filter="url(#shadow)">
          <rect x="70" y="70" width="160" height="100" rx="28" fill="url(#shell)" stroke="#b8bcc8" stroke-width="3"/>
        </g>
        <path d="M92 80 Q110 74 140 76" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.8"/>

        <!-- Screen -->
        <rect x="88" y="88" width="124" height="64" rx="18" fill="url(#screen)"/>
        <rect x="88" y="88" width="124" height="64" rx="18" fill="none" stroke="#3a3f4b" stroke-width="1.5"/>
        <path d="M104 96 Q150 90 196 96" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" opacity="0.08"/>

        <!-- Eyes: blink, excited and curious changes, soft green glow -->
        <g filter="url(#glow)">
          {eye(125)}
          {eye(175)}
        </g>

        <!-- Surprise smile: draws in, holds, fades out -->
        <path d="M136 142 Q150 152 164 142" fill="none" stroke="#6fe83a" stroke-width="4"
          stroke-linecap="round" pathLength="100" stroke-dasharray="100 100" filter="url(#glow)">
          {animate("stroke-dashoffset", SMILE_DRAW, spline=True)}
          {animate("opacity", SMILE_OPACITY, spline=True)}
        </path>
      </g>
    </g>

    <!-- "Hi!" speech bubble, pops in beside the head -->
    <g transform="translate(250 42)">
      <g>
        {animate_transform("scale", BUBBLE_SCALE)}
        <g filter="url(#shadow)">
          <ellipse rx="38" ry="21" fill="#ffffff"/>
          <path d="M-14 16 L-22 31 L-3 20 Z" fill="#ffffff"/>
        </g>
        <text x="0" y="6" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#1b1d24">Hi!</text>
      </g>
    </g>
  </g>
</svg>
'''


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(build_svg(), encoding="utf-8")
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
