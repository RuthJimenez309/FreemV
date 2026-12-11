# -*- coding: utf-8 -*-
"""Fondos vectoriales (caricatura plana) para las escenas."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "video" / "assets" / "bg"
OUT.mkdir(parents=True, exist_ok=True)

CHALK = "#dceee2"


def classroom(sky1, sky2, wall1, wall2, floor, sun_y, sun_color, warm=False):
    shadow = "#c9a97f" if not warm else "#c98f5a"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">
  <defs>
    <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{wall1}"/><stop offset="1" stop-color="{wall2}"/></linearGradient>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky1}"/><stop offset="1" stop-color="{sky2}"/></linearGradient>
    <linearGradient id="board" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a5245"/><stop offset="1" stop-color="#1f4036"/></linearGradient>
  </defs>
  <rect width="1920" height="1080" fill="url(#wall)"/>
  <rect y="812" width="1920" height="268" fill="{floor}"/>
  <rect y="806" width="1920" height="18" fill="{shadow}" opacity="0.55"/>

  <!-- ventana -->
  <rect x="110" y="150" width="560" height="440" rx="30" fill="url(#sky)" stroke="#a8845e" stroke-width="18"/>
  <circle cx="250" cy="{sun_y}" r="54" fill="{sun_color}" opacity="0.95"/>
  <ellipse cx="470" cy="280" rx="86" ry="30" fill="#ffffff" opacity="0.85"/>
  <ellipse cx="540" cy="306" rx="56" ry="22" fill="#ffffff" opacity="0.7"/>
  <ellipse cx="330" cy="380" rx="64" ry="22" fill="#ffffff" opacity="0.55"/>
  <path d="M390 168 L390 572 M128 370 L652 370" stroke="#a8845e" stroke-width="14"/>
  <rect x="110" y="150" width="560" height="440" rx="30" fill="none" stroke="#8b6a48" stroke-width="6"/>

  <!-- pizarra -->
  <rect x="760" y="150" width="1010" height="470" rx="26" fill="url(#board)" stroke="#a8845e" stroke-width="18"/>
  <rect x="786" y="176" width="958" height="418" rx="14" fill="none" stroke="{CHALK}" stroke-width="4" opacity="0.25"/>
  <text x="1265" y="330" font-family="Verdana, sans-serif" font-weight="700" font-size="86" letter-spacing="8" fill="{CHALK}" text-anchor="middle" opacity="0.92">CIBERSEGURIDAD</text>
  <text x="1265" y="392" font-family="Verdana, sans-serif" font-size="30" letter-spacing="10" fill="{CHALK}" text-anchor="middle" opacity="0.55">PROTEGE TU MUNDO DIGITAL</text>
  <!-- dibujos de tiza -->
  <g fill="none" stroke="{CHALK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" opacity="0.8">
    <path d="M880 470 l0 -28 a34 34 0 0 1 68 0 l0 28"/>
    <rect x="866" y="470" width="96" height="72" rx="12"/>
    <circle cx="914" cy="504" r="9"/><path d="M914 512 l0 14"/>
    <path d="M1180 560 l46 -46 a20 20 0 0 0 -28 -28 l-46 46 -10 38 z"/>
    <path d="M1210 470 l28 28"/>
    <path d="M1420 486 a70 70 0 0 1 92 0 M1400 514 a98 98 0 0 1 132 0 M1452 542 a26 26 0 0 1 28 0" />
    <circle cx="1466" cy="566" r="7" fill="{CHALK}"/>
    <path d="M1590 470 l56 0 0 56 M1646 470 a70 70 0 0 0 -70 70"/>
  </g>

  <!-- carteles -->
  <rect x="1180" y="40" width="150" height="86" rx="12" fill="#f6c453" opacity="0.9"/>
  <rect x="1350" y="40" width="150" height="86" rx="12" fill="#7ec8e3" opacity="0.85"/>
  <rect x="1520" y="40" width="150" height="86" rx="12" fill="#f49ac1" opacity="0.85"/>

  <!-- planta -->
  <g transform="translate(1790,660)">
    <path d="M-40 120 q40 -90 0 -150 q40 60 40 150 z" fill="#4e9b6b"/>
    <path d="M0 120 q-50 -70 -10 -130 q-20 70 10 130 z" fill="#5cb37d"/>
    <path d="M20 120 q60 -60 40 -120 q-10 70 -40 120 z" fill="#3f8a5d"/>
    <path d="M-56 118 h112 l-16 92 h-80 z" fill="#d98b5f"/>
    <rect x="-62" y="108" width="124" height="22" rx="10" fill="#c4764c"/>
  </g>

  <!-- escritorios -->
  <g>
    <g transform="translate(120,800)">
      <rect x="0" y="0" width="420" height="34" rx="14" fill="#c98f5a"/>
      <rect x="8" y="34" width="26" height="170" rx="8" fill="#a9743f"/>
      <rect x="386" y="34" width="26" height="170" rx="8" fill="#a9743f"/>
      <rect x="50" y="60" width="320" height="16" rx="8" fill="#b87f4c" opacity="0.7"/>
    </g>
    <g transform="translate(700,860)">
      <rect x="0" y="0" width="440" height="36" rx="14" fill="#c98f5a"/>
      <rect x="10" y="36" width="28" height="180" rx="8" fill="#a9743f"/>
      <rect x="402" y="36" width="28" height="180" rx="8" fill="#a9743f"/>
      <rect x="60" y="64" width="330" height="16" rx="8" fill="#b87f4c" opacity="0.7"/>
    </g>
    <g transform="translate(1330,800)">
      <rect x="0" y="0" width="420" height="34" rx="14" fill="#c98f5a"/>
      <rect x="8" y="34" width="26" height="170" rx="8" fill="#a9743f"/>
      <rect x="386" y="34" width="26" height="170" rx="8" fill="#a9743f"/>
      <rect x="50" y="60" width="320" height="16" rx="8" fill="#b87f4c" opacity="0.7"/>
    </g>
  </g>
  {"" if not warm else '<rect width="1920" height="1080" fill="#ff8a3d" opacity="0.10"/>'}
</svg>'''


def abstract():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fbf7ee"/><stop offset="1" stop-color="#f2ead9"/></linearGradient>
    <pattern id="dots" width="44" height="44" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="2" fill="#1c2333" opacity="0.06"/></pattern>
  </defs>
  <rect width="1920" height="1080" fill="url(#bg)"/>
  <rect width="1920" height="1080" fill="url(#dots)"/>
  <circle cx="180" cy="900" r="340" fill="#5b5bd6" opacity="0.07"/>
  <circle cx="1760" cy="180" r="300" fill="#10b981" opacity="0.08"/>
  <circle cx="1620" cy="980" r="240" fill="#f5b21b" opacity="0.10"/>
  <path d="M0 980 Q480 900 960 980 T1920 950 L1920 1080 L0 1080 Z" fill="#ffffff" opacity="0.55"/>
</svg>'''


if __name__ == "__main__":
    (OUT / "aula.svg").write_text(classroom("#bfe6ff", "#eaf8ff", "#fdf6ea", "#f3e6d2", "#e5d2b6", 290, "#ffd166"), encoding="utf-8")
    (OUT / "cierre.svg").write_text(classroom("#ffd7a8", "#ffe9c9", "#fdf1e0", "#f6e3c8", "#e8cfa8", 360, "#ffb347", warm=True), encoding="utf-8")
    (OUT / "abstract.svg").write_text(abstract(), encoding="utf-8")
    print("Fondos generados")
