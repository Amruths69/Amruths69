from pathlib import Path

WIDTH, HEIGHT = 300, 360
NAME = "Amruth"
BOB_PX = 10          # how far the head moves up/down
DURATION = "2s"      # one full up-and-down cycle
OUTPUT = Path("assets/amruth-bot.svg")


def build_svg() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}">
  <!-- Shadow -->
  <ellipse cx="150" cy="335" rx="70" ry="10" fill="#000" opacity="0.08"/>

  <!-- Body -->
  <rect x="90" y="190" width="120" height="130" rx="34" fill="#f4f5f8" stroke="#b8bcc8" stroke-width="3"/>
  <!-- Body top seam -->
  <path d="M100 215 Q150 225 200 215" fill="none" stroke="#d6d9e2" stroke-width="3" stroke-linecap="round"/>

  <!-- Neck -->
  <rect x="140" y="160" width="20" height="40" rx="6" fill="#c9ccd6"/>

  <!-- Arms (static) -->
  <rect x="76" y="225" width="22" height="60" rx="11" fill="#e3e5ec" stroke="#b8bcc8" stroke-width="2"/>
  <rect x="202" y="225" width="22" height="60" rx="11" fill="#e3e5ec" stroke="#b8bcc8" stroke-width="2"/>

  <!-- Name label on body -->
  <text x="150" y="300" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="bold" fill="#aeb2bf" letter-spacing="1">{NAME}</text>

  <!-- HEAD: everything in this group bobs up and down -->
  <g>
    <animateTransform attributeName="transform" type="translate"
      values="0 0; 0 -{BOB_PX}; 0 0" keyTimes="0; 0.5; 1" dur="{DURATION}"
      repeatCount="indefinite" calcMode="spline"
      keySplines="0.42 0 0.58 1; 0.42 0 0.58 1"/>

    <!-- Head shell -->
    <rect x="70" y="70" width="160" height="100" rx="28" fill="#f4f5f8" stroke="#b8bcc8" stroke-width="3"/>

    <!-- Screen -->
    <rect x="88" y="88" width="124" height="64" rx="18" fill="#1b1d24"/>

    <!-- Eyes (blink every 4 seconds) -->
    <g fill="#6fe83a">
      <rect x="118" y="108" width="14" height="28" rx="7">
        <animate attributeName="y" values="108; 120; 108; 108" keyTimes="0; 0.02; 0.04; 1" dur="4s" repeatCount="indefinite"/>
        <animate attributeName="height" values="28; 4; 28; 28" keyTimes="0; 0.02; 0.04; 1" dur="4s" repeatCount="indefinite"/>
      </rect>
      <rect x="168" y="108" width="14" height="28" rx="7">
        <animate attributeName="y" values="108; 120; 108; 108" keyTimes="0; 0.02; 0.04; 1" dur="4s" repeatCount="indefinite"/>
        <animate attributeName="height" values="28; 4; 28; 28" keyTimes="0; 0.02; 0.04; 1" dur="4s" repeatCount="indefinite"/>
      </rect>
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
