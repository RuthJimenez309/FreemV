# -*- coding: utf-8 -*-
"""Genera los retratos vectoriales (caricatura plana) de los 6 personajes."""
import json, os, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "personajes"
OUT.mkdir(parents=True, exist_ok=True)

CHARACTERS = {
    "victoria": dict(
        skin="#f0c098", skin_sh="#dda87e", hair="#3b2417", hair_hi="#5a3a26",
        outfit="#f5b21b", outfit_sh="#d9950c", shirt="#fff7e6",
        style="long_wavy", glasses=False, beard=False, blush="#f19a8f",
        accessory="backpack", initials="VA",
    ),
    "yesy": dict(
        skin="#e8b184", skin_sh="#d19668", hair="#2e1c14", hair_hi="#4a2e20",
        outfit="#ef6aa0", outfit_sh="#d24c83", shirt="#ffffff",
        style="curly_pony", glasses=True, beard=False, blush="#ee9a93",
        accessory="notebook", initials="YH",
    ),
    "ruth": dict(
        skin="#d9a271", skin_sh="#c08b5c", hair="#22160f", hair_hi="#3a2618",
        outfit="#5b5bd6", outfit_sh="#4545b0", shirt="#f4f6ff",
        style="bob", glasses=False, beard=False, blush="#d98f7f",
        accessory="tablet", initials="RJ",
    ),
    "enma": dict(
        skin="#c98f60", skin_sh="#ad7549", hair="#4a2d1c", hair_hi="#6b442c",
        outfit="#19b98a", outfit_sh="#0f9470", shirt="#f0fff9",
        style="shoulder_wavy", glasses=False, beard=False, blush="#cc8574",
        accessory="folder", initials="EE",
    ),
    "jose": dict(
        skin="#b97c4e", skin_sh="#9c6339", hair="#16100c", hair_hi="#2c2119",
        outfit="#1f9fd1", outfit_sh="#1583b0", shirt="#ffffff",
        style="short", glasses=False, beard=True, blush="#a96b4a",
        accessory="lanyard", initials="JH",
    ),
    "maria": dict(
        skin="#e3ab7c", skin_sh="#c98f61", hair="#1d1310", hair_hi="#3a2822",
        outfit="#9b5de5", outfit_sh="#7c3fc4", shirt="#ffffff",
        style="long_straight", glasses=False, beard=False, blush="#e2968c",
        accessory="laptop", initials="MY",
    ),
}


def hair_back(style, c):
    h, hi = c["hair"], c["hair_hi"]
    if style in ("long_wavy", "long_straight"):
        return f'<path d="M112 214 C104 128 150 96 200 96 C250 96 296 128 288 214 L292 372 C292 392 272 398 262 380 L254 300 L146 300 L138 380 C128 398 108 392 108 372 Z" fill="{h}"/>'
    if style == "shoulder_wavy":
        return f'<path d="M118 210 C112 132 152 100 200 100 C248 100 288 132 282 210 L288 330 C288 348 268 352 258 336 L250 292 L150 292 L142 336 C132 352 112 348 112 330 Z" fill="{h}"/>'
    if style == "curly_pony":
        return f'<circle cx="292" cy="150" r="42" fill="{h}"/><circle cx="316" cy="128" r="26" fill="{h}"/><circle cx="322" cy="168" r="22" fill="{h}"/><path d="M120 212 C116 134 154 104 200 104 C246 104 284 134 280 212 Z" fill="{h}"/>'
    if style == "bob":
        return f'<path d="M116 212 C112 132 152 100 200 100 C248 100 288 132 284 212 L288 306 C288 322 272 328 260 314 L252 268 L148 268 L140 314 C128 328 112 322 112 306 Z" fill="{h}"/>'
    return f'<path d="M122 208 C120 138 156 108 200 108 C244 108 280 138 278 208 Z" fill="{h}"/>'


def hair_front(style, c):
    h, hi = c["hair"], c["hair_hi"]
    if style == "long_wavy":
        return (f'<path d="M128 190 C130 130 165 112 206 116 C250 120 272 150 270 190 '
                f'C256 168 236 156 210 158 C182 160 158 172 146 194 C140 204 130 202 128 190 Z" fill="{h}"/>'
                f'<path d="M240 128 C262 138 272 160 268 186 C260 166 250 152 236 144 Z" fill="{hi}" opacity="0.55"/>')
    if style == "curly_pony":
        return (f'<path d="M126 196 C126 134 162 110 204 112 C248 114 276 144 274 196 '
                f'C262 172 242 158 218 160 C194 162 170 172 154 192 C146 202 132 206 126 196 Z" fill="{h}"/>'
                f'<circle cx="150" cy="136" r="20" fill="{h}"/><circle cx="186" cy="124" r="22" fill="{h}"/>'
                f'<circle cx="222" cy="126" r="20" fill="{h}"/><circle cx="250" cy="142" r="17" fill="{h}"/>')
    if style == "bob":
        return (f'<path d="M128 196 C128 136 162 108 202 110 C246 112 272 142 272 196 '
                f'L266 170 C256 152 236 142 206 142 C176 142 152 152 138 172 Z" fill="{h}"/>')
    if style == "shoulder_wavy":
        return (f'<path d="M128 198 C126 140 162 110 204 112 C246 114 274 142 272 198 '
                f'C258 172 240 160 216 160 C190 160 166 174 152 198 C144 210 130 210 128 198 Z" fill="{h}"/>'
                f'<path d="M150 132 C176 118 210 116 236 128 C214 124 188 126 168 136 Z" fill="{hi}" opacity="0.5"/>')
    if style == "long_straight":
        return (f'<path d="M126 198 C124 136 160 108 202 110 C246 112 276 142 274 198 '
                f'C262 174 244 162 220 162 C196 162 172 172 156 194 C148 204 130 208 126 198 Z" fill="{h}"/>'
                f'<path d="M200 110 L206 162 L214 162 L208 110 Z" fill="{hi}" opacity="0.35"/>')
    return (f'<path d="M130 196 C130 140 164 112 204 114 C244 116 272 142 270 196 '
            f'C256 168 236 156 210 156 C184 156 160 168 146 192 C140 200 132 204 130 196 Z" fill="{h}"/>')


def beard(c):
    if not c["beard"]:
        return ""
    d = c["skin_sh"]
    return (f'<path d="M136 244 C138 292 162 320 200 322 C238 320 262 292 264 244 '
            f'C258 286 234 302 200 302 C166 302 142 286 136 244 Z" fill="{d}" opacity="0.95"/>'
            f'<path d="M168 258 C176 266 188 270 200 270 C212 270 224 266 232 258 '
            f'C224 272 212 278 200 278 C188 278 176 272 168 258 Z" fill="#2a1a12" opacity="0.85"/>')


def glasses(c):
    if not c["glasses"]:
        return ""
    return ('<g fill="none" stroke="#2b2b33" stroke-width="4" opacity="0.9">'
            '<rect x="152" y="196" width="42" height="34" rx="12"/>'
            '<rect x="206" y="196" width="42" height="34" rx="12"/>'
            '<path d="M194 208 L206 208"/><path d="M152 206 L136 210"/><path d="M248 206 L264 210"/></g>')


def svg(key, c):
    initials = c["initials"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 480" width="400" height="480">
  <defs>
    <linearGradient id="shirt-{key}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{c['outfit']}"/><stop offset="1" stop-color="{c['outfit_sh']}"/>
    </linearGradient>
  </defs>
  <g>
    {hair_back(c['style'], c)}
    <!-- torso -->
    <path d="M96 480 C96 396 134 344 200 344 C266 344 304 396 304 480 Z" fill="url(#shirt-{key})"/>
    <path d="M170 350 L200 392 L230 350 L246 360 L214 414 L186 414 L154 360 Z" fill="{c['shirt']}" opacity="0.95"/>
    <path d="M186 414 L200 442 L214 414 Z" fill="{c['skin_sh']}"/>
    <!-- neck -->
    <rect x="180" y="296" width="40" height="58" rx="18" fill="{c['skin']}"/>
    <path d="M180 320 C188 336 212 336 220 320 L220 344 L180 344 Z" fill="{c['skin_sh']}" opacity="0.55"/>
    <!-- ears -->
    <circle cx="126" cy="236" r="14" fill="{c['skin']}"/>
    <circle cx="274" cy="236" r="14" fill="{c['skin']}"/>
    <!-- head -->
    <ellipse cx="200" cy="222" rx="74" ry="84" fill="{c['skin']}"/>
    <path d="M200 306 C178 306 160 296 150 280 C168 292 184 298 200 298 C216 298 232 292 250 280 C240 296 222 306 200 306 Z" fill="{c['skin_sh']}" opacity="0.45"/>
    {beard(c)}
    {hair_front(c['style'], c)}
    <!-- eyebrows -->
    <path d="M158 186 C166 178 182 178 190 184" stroke="#2a1a12" stroke-width="7" stroke-linecap="round" fill="none"/>
    <path d="M210 184 C218 178 234 178 242 186" stroke="#2a1a12" stroke-width="7" stroke-linecap="round" fill="none"/>
    <!-- eyes -->
    <ellipse cx="172" cy="212" rx="12" ry="14" fill="#fff"/>
    <ellipse cx="228" cy="212" rx="12" ry="14" fill="#fff"/>
    <circle cx="173" cy="213" r="6.5" fill="#2b1d14"/>
    <circle cx="229" cy="213" r="6.5" fill="#2b1d14"/>
    <circle cx="175" cy="210" r="2.4" fill="#fff"/>
    <circle cx="231" cy="210" r="2.4" fill="#fff"/>
    <!-- nose -->
    <path d="M200 224 C196 242 196 250 202 254" stroke="{c['skin_sh']}" stroke-width="5" stroke-linecap="round" fill="none"/>
    <!-- mouth -->
    <path d="M176 266 C186 280 214 280 224 266 C218 288 182 288 176 266 Z" fill="#8c3b34"/>
    <path d="M180 268 C190 272 210 272 220 268 C212 276 188 276 180 268 Z" fill="#fff" opacity="0.9"/>
    <!-- blush -->
    <ellipse cx="144" cy="248" rx="16" ry="10" fill="{c['blush']}" opacity="0.35"/>
    <ellipse cx="256" cy="248" rx="16" ry="10" fill="{c['blush']}" opacity="0.35"/>
    {glasses(c)}
    <!-- badge -->
    <circle cx="268" cy="452" r="26" fill="#171b26"/>
    <circle cx="268" cy="452" r="26" fill="none" stroke="#fff" stroke-width="3" opacity="0.85"/>
    <text x="268" y="459" font-family="Arial, sans-serif" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">{initials}</text>
  </g>
</svg>'''


def main():
    for key, c in CHARACTERS.items():
        (OUT / f"{key}.svg").write_text(svg(key, c), encoding="utf-8")
    print("SVG generados:", len(CHARACTERS))

    guion = json.loads((ROOT / "guion" / "guion.json").read_text(encoding="utf-8"))
    lines = ["# Personajes", "", "| Personaje | Rol | Voz (edge-tts) | Archivo |", "|---|---|---|---|"]
    for key, p in guion["personajes"].items():
        lines.append(f"| {p['nombre']} | {p['rol']} | `{p['voz']}` | `{key}.svg` |")
    (OUT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
