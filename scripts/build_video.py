# -*- coding: utf-8 -*-
"""Construye index.html (composicion HyperFrames) a partir del guion y la linea de tiempo."""
import json, pathlib, shutil, html, base64

ROOT = pathlib.Path(__file__).resolve().parent.parent
VIDEO = ROOT / "video"
TL = json.loads((VIDEO / "timeline.json").read_text(encoding="utf-8"))
G = json.loads((ROOT / "guion" / "guion.json").read_text(encoding="utf-8"))
P = G["personajes"]

_URI_CACHE = {}


def uri(path):
    """Incrusta un SVG como data URI para que el render no dependa de archivos externos."""
    if path not in _URI_CACHE:
        data = (ROOT / path).read_bytes()
        _URI_CACHE[path] = "data:image/svg+xml;base64," + base64.b64encode(data).decode("ascii")
    return _URI_CACHE[path]


def img_tag(path, cls="", alt=""):
    return f'<img class="{cls}" src="{uri(path)}" alt="{alt}">'

# copia de retratos al proyecto de video
src = ROOT / "personajes"
dst = VIDEO / "assets" / "personajes"
dst.mkdir(parents=True, exist_ok=True)
for svg in src.glob("*.svg"):
    shutil.copy2(svg, dst / svg.name)

ACCENT = {
    "s1": "#f59e0b", "s2": "#ec4899", "s3": "#5b5bd6", "s4": "#10b981", "s5": "#1f9fd1",
    "s6": "#9b5de5", "s7": "#f59e0b", "s8": "#10b981", "s9": "#ec4899", "s10": "#5b5bd6",
}
BG = {
    "s1": "aula", "s2": "aula", "s3": "abstract", "s4": "abstract", "s5": "abstract",
    "s6": "abstract", "s7": "abstract", "s8": "abstract", "s9": "abstract", "s10": "cierre",
}
CAST = {
    "s1": ["victoria"], "s2": ["victoria", "yesy"], "s3": ["ruth"], "s4": ["enma"],
    "s5": ["jose"], "s6": ["maria"], "s7": ["ruth"], "s8": ["enma", "jose", "maria", "ruth"],
    "s9": ["yesy", "maria", "jose"], "s10": ["ruth", "victoria", "yesy", "todos"],
}

ICONS = {
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
    "lock": '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "eye": '<path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/>',
    "server": '<rect x="2" y="3" width="20" height="7" rx="2"/><rect x="2" y="14" width="20" height="7" rx="2"/><path d="M6 6.5h.01M6 17.5h.01"/>',
    "key": '<circle cx="7.5" cy="15.5" r="4.5"/><path d="M11 12L20 3M17 6l3 3M14 9l3 3"/>',
    "wifi": '<path d="M2 8.5a16 16 0 0 1 20 0M5 12a11 11 0 0 1 14 0M8.5 15.5a6 6 0 0 1 7 0"/><circle cx="12" cy="19" r="1"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="3"/><path d="M3 6l9 7 9-7"/>',
    "alert": '<path d="M12 3l9.5 17h-19z"/><path d="M12 9v5M12 17.5h.01"/>',
    "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.5 2.5L16 9.5"/>',
    "question": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.4 2.3c-.6.3-.9.8-.9 1.4v.6M12 17h.01"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "phone": '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M10 18h4"/>',
    "backup": '<path d="M4 4v6h6"/><path d="M4.5 15a8 8 0 1 0 1.6-8.3L4 10"/><path d="M12 8v5l3 2"/>',
    "users": '<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0"/><path d="M16 4.5a4 4 0 0 1 0 7M18 14a7 7 0 0 1 4 7"/>',
    "spark": '<path d="M12 2l2.2 6.8L21 11l-6.8 2.2L12 20l-2.2-6.8L3 11l6.8-2.2z"/>',
    "school": '<path d="M3 10l9-6 9 6v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1z"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a15 15 0 0 1 0 18M12 3a15 15 0 0 0 0 18"/>',
}


def ico(name, size=30, cls=""):
    return (f'<svg class="ico {cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true">{ICONS[name]}</svg>')


def esc(t):
    return html.escape(t, quote=False)


def cast_panel(sc):
    first = sc["lineas"][0]["quien"]
    items = []
    for key in CAST[sc["id"]]:
        if key == "todos":
            if first == "todos":
                op = 1
            else:
                op = 0
            minis = "".join(
                f'<div class="mini">{img_tag(f"personajes/{k}.svg")}<span>{P[k]["nombre"].split()[0]}</span></div>'
                for k in ["victoria", "yesy", "ruth", "enma", "jose", "maria"]
            )
            items.append(f'<div class="sp group" id="sp-todos" style="opacity:{op}">'
                         f'<div class="group-grid">{minis}</div>'
                         f'<div class="sp-name">El aula</div><div class="sp-role">Todos juntos</div></div>')
            continue
        p = P[key]
        op = 1 if key == first else 0
        items.append(
            f'<div class="sp" id="sp-{key}" style="opacity:{op};--c:{p["color"]}">'
            f'<div class="sp-photo">{img_tag(f"personajes/{key}.svg", alt=esc(p["nombre"]))}</div>'
            f'<div class="sp-meta"><div class="sp-name">{esc(p["nombre"])}</div>'
            f'<div class="sp-role">{esc(p["rol"])}</div></div></div>'
        )
    return ('<aside class="cast"><div class="live"><span class="live-dot"></span>EN VIVO</div>'
            + "".join(items) + "</aside>")


def scene_open(sc, idx):
    acc = ACCENT[sc["id"]]
    bg = img_tag(f'video/assets/bg/{BG[sc["id"]]}.svg', "bg")
    return (f'<section class="scene clip" id="sc-{sc["id"]}" data-start="{sc["start"]:.3f}" '
            f'data-duration="{sc["end"]-sc["start"]:.3f}" data-track-index="0" style="--accent:{acc}">'
            f'{bg}'
            f'<div class="scene-no"><b>{idx:02d}</b><span>/ {len(TL["escenas"]):02d}</span></div>'
            f'<div class="scene-inner"><div class="kicker">{idx:02d} · {esc(sc["titulo"])}</div>')


def scene_close(sc):
    return '</div>' + cast_panel(sc) + '</section>'


def content_s1(sc):
    return f'''
      <h1 class="scene-title">La ciberseguridad<br>nos toca a todos</h1>
      <p class="lead reveal">Seis voces, un mismo mensaje: proteger nuestros datos es proteger nuestro futuro.</p>
      <div class="chips">
        <span class="chip reveal">{ico("lock", 24)} Datos personales</span>
        <span class="chip reveal">{ico("globe", 24)} Vida digital</span>
        <span class="chip reveal">{ico("shield", 24)} Buenos hábitos</span>
      </div>
      <div class="bubbles">
        <div class="bubble b1">{ico("mail", 54)}</div>
        <div class="bubble b2">{ico("key", 50)}</div>
        <div class="bubble b3">{ico("wifi", 52)}</div>
        <div class="bubble b4">{ico("shield", 56)}</div>
      </div>'''


def content_s2(sc):
    cards = []
    for k, key in enumerate(["ruth", "enma", "jose", "maria", "victoria", "yesy"]):
        p = P[key]
        cards.append(
            f'<div class="pcard reveal" style="--c:{p["color"]}">'
            f'{img_tag(f"personajes/{key}.svg")}'
            f'<div><b>{esc(p["nombre"])}</b><span>{esc(p["rol"])}</span></div></div>'
        )
    return ('<h2 class="scene-title sm">Hoy nos acompañan</h2>'
            '<div class="panel-grid">' + "".join(cards) + "</div>")


def content_s3(sc):
    pillars = [
        ("server", "#5b5bd6", "Disponibilidad", "La información está ahí cuando la necesitas."),
        ("eye", "#10b981", "Confidencialidad", "Solo la ven las personas autorizadas."),
        ("shield", "#f59e0b", "Integridad", "Nadie puede modificarla sin permiso."),
    ]
    cards = "".join(
        f'<div class="pillar reveal" style="--c:{c}"><div class="pico">{ico(i, 34)}</div>'
        f'<h3>{t}</h3><p>{d}</p></div>' for i, c, t, d in pillars
    )
    return ('<h2 class="scene-title sm">¿Qué protege la ciberseguridad?</h2>'
            '<p class="lead reveal">Tres principios que verás en cualquier conversación sobre seguridad.</p>'
            f'<div class="pillars">{cards}</div>')


def content_s4(sc):
    return '''
      <h2 class="scene-title sm">Phishing: te pescan con confianza</h2>
      <div class="mail-wrap">
        <div class="mail reveal">
          <div class="mail-top"><span class="dot r"></span><span class="dot y"></span><span class="dot g"></span><span class="mail-title">Bandeja de entrada</span></div>
          <div class="mail-row"><span><b>De:</b> soporte@banco-seguro-info.com</span><span class="tag-red">remitente falso</span></div>
          <div class="mail-row"><span><b>Asunto:</b> URGENTE: tu cuenta será bloqueada</span></div>
          <div class="mail-body">Estimado cliente: detectamos actividad sospechosa. Verifica tus datos en las próximas <b>24 horas</b> o perderás el acceso.<br><span class="fake-link">https://banco-seguro.info/verificar</span></div>
        </div>
        <div class="flags">
          <div class="flagcard reveal">Urgencia artificial<span>Te apuran para que no pienses.</span></div>
          <div class="flagcard reveal">Remitente desconocido<span>El nombre engaña; mira la dirección real.</span></div>
          <div class="flagcard reveal">Enlace que no coincide<span>Pasa el cursor antes de hacer clic.</span></div>
        </div>
      </div>'''


def content_s5(sc):
    files = ["Tarea_final.docx", "Fotos_vacaciones.zip", "Notas_examen.xlsx", "Proyecto_grupo.pptx"]
    rows = "".join(
        f'<div class="file locked"><span class="fico">{ico("file", 24)}</span>{f}<span class="flock">{ico("lock", 22)}</span></div>'
        for f in files
    )
    return f'''
      <h2 class="scene-title sm">Ransomware: tus archivos secuestrados</h2>
      <div class="split">
        <div class="win reveal">
          <div class="win-top">Mis documentos</div>{rows}
          <div class="ransom">{ico("alert", 22)} TUS ARCHIVOS ESTÁN CIFRADOS · PAGA PARA RECUPERARLOS</div>
        </div>
        <div class="backup reveal">
          <div class="big-ico">{ico("backup", 86)}</div>
          <h3>Respaldo seguro</h3>
          <p>Copia en disco externo o en la nube. Si te atacan, restauras y sigues.</p>
          <div class="ok">{ico("check", 22)} Restauración lista</div>
        </div>
      </div>'''


def content_s6(sc):
    return f'''
      <h2 class="scene-title sm">Contraseñas que sí resisten</h2>
      <div class="pass-grid">
        <div class="pass-card reveal bad">
          <label>Contraseña actual</label>
          <div class="pfield">123456 <span class="eye">{ico("eye", 24)}</span></div>
          <div class="meter"><i></i><i></i><i></i><i></i></div>
          <div class="meter-label">Muy débil · se adivina en segundos</div>
        </div>
        <div class="pass-card reveal good">
          <label>Contraseña recomendada</label>
          <div class="pfield">Cafe·Montana·2026! <span class="eye">{ico("eye", 24)}</span></div>
          <div class="meter"><i></i><i></i><i></i><i></i></div>
          <div class="meter-label">Fuerte · única para cada cuenta</div>
        </div>
        <div class="twofa reveal">
          <span class="twofa-ico">{ico("phone", 34)}</span>
          <div><b>Verificación en dos pasos</b><span>Aunque roben tu contraseña, sin el código no entran.</span></div>
          <div class="code">6 2 8 4 1 9</div>
        </div>
      </div>'''


def content_s7(sc):
    bars = [("Phishing", 92, "#ec4899"), ("Fraude en línea", 74, "#f59e0b"),
            ("Robo de cuentas", 58, "#1f9fd1"), ("Ransomware", 40, "#10b981")]
    rows = "".join(
        f'<div class="bar"><div class="lab"><span>{n}</span></div>'
        f'<div class="track"><div class="fill" style="width:{v}%;background:{c}"></div></div></div>'
        for n, v, c in bars
    )
    return f'''
      <h2 class="scene-title sm">El tamaño del problema</h2>
      <div class="stats">
        <div class="bigstat reveal">
          <div class="big-ico">{ico("globe", 78)}</div>
          <div class="bignum">+1.000 M</div>
          <div class="biglab">de intentos de ataque cada día en el mundo</div>
        </div>
        <div class="bars reveal">
          <div class="bars-title">Incidentes más reportados en la región</div>
          {rows}
          <div class="note">Esquema ilustrativo para comparar frecuencia relativa.</div>
        </div>
      </div>'''


def content_s8(sc):
    items = [
        ("s8-1", "check", "Actualiza sistema y aplicaciones"),
        ("s8-1", "check", "Contraseñas únicas y largas"),
        ("s8-2", "check", "Verificación en dos pasos"),
        ("s8-3", "check", "Desconfía de enlaces y archivos"),
        ("s8-3", "check", "Copias de seguridad probadas"),
        ("s8-4", "check", "Piensa antes de compartir"),
    ]
    cards = []
    for i, (at, ic, txt) in enumerate(items, 1):
        cards.append(
            f'<div class="check" data-at="{at}"><span class="num">{i}</span>'
            f'<span class="check-ico">{ico(ic, 28)}</span>{txt}</div>'
        )
    return ('<h2 class="scene-title sm">Cinco hábitos que te protegen</h2>'
            f'<div class="checklist">{"".join(cards)}</div>'
            '<div class="gold-rule reveal">' + ico("spark", 26) + ' Si parece demasiado bueno para ser verdad, es una trampa.</div>')


def content_s9(sc):
    return f'''
      <h2 class="scene-title sm">Preguntas del aula</h2>
      <div class="qa">
        <div class="qcard reveal">
          <div class="qmark">?</div>
          <h3>¿Reutilizar la misma contraseña?</h3>
          <p>Una filtración puede abrir todas tus cuentas: es una llave maestra.</p>
          <div class="qtag">{ico("key", 20)} Credential stuffing</div>
        </div>
        <div class="qcard reveal">
          <div class="qmark">?</div>
          <h3>¿Es seguro el wifi público?</h3>
          <p>Puede ser espiado o falsificado. Evita bancos y usa una VPN de confianza.</p>
          <div class="qtag">{ico("wifi", 20)} Redes abiertas</div>
        </div>
      </div>'''


def content_s10(sc):
    minis = "".join(
        f'<div class="fmini">{img_tag(f"personajes/{k}.svg")}<span>{P[k]["nombre"].split()[0]}</span></div>'
        for k in ["victoria", "yesy", "ruth", "enma", "jose", "maria"]
    )
    return f'''
      <h2 class="scene-title">Gracias por<br>acompañarnos</h2>
      <p class="lead reveal">La mejor defensa empieza por uno mismo.</p>
      <div class="finale-cast reveal">{minis}</div>
      <div class="cta reveal">{ico("shield", 30)} Comparte este video · Navega seguro</div>'''


CONTENT = {"s1": content_s1, "s2": content_s2, "s3": content_s3, "s4": content_s4, "s5": content_s5,
           "s6": content_s6, "s7": content_s7, "s8": content_s8, "s9": content_s9, "s10": content_s10}


def build_scenes():
    out = []
    for i, sc in enumerate(TL["escenas"], 1):
        out.append(scene_open(sc, i) + CONTENT[sc["id"]](sc) + scene_close(sc))
    return "".join(out)


def build_intro_outro():
    start_intro, dur_intro = 0.0, TL["intro"]
    last = TL["escenas"][-1]
    end_start, end_dur = last["end"], TL["duracion"] - last["end"]
    intro = f'''
    <section class="scene clip card-scene" id="sc-intro" data-start="0.000" data-duration="{dur_intro:.3f}" data-track-index="0" style="--accent:#5b5bd6">
      {img_tag("video/assets/bg/abstract.svg", "bg")}
      <div class="intro-wrap">
        <div class="intro-logo reveal-auto">{ico("shield", 96)}</div>
        <div class="intro-kicker reveal-auto">CIBER AULA PRESENTA</div>
        <h1 class="intro-title reveal-auto">Ciberseguridad:<br>protege tu mundo digital</h1>
        <div class="intro-sub reveal-auto">Clase abierta · 11 minutos</div>
      </div>
    </section>'''
    names = "".join(
        f'<div class="credit">{img_tag(f"personajes/{k}.svg")}<b>{esc(P[k]["nombre"])}</b><span>{esc(P[k]["rol"])}</span></div>'
        for k in ["ruth", "enma", "jose", "maria", "victoria", "yesy"]
    )
    outro = f'''
    <section class="scene clip card-scene" id="sc-outro" data-start="{end_start:.3f}" data-duration="{end_dur:.3f}" data-track-index="0" style="--accent:#5b5bd6">
      {img_tag("video/assets/bg/cierre.svg", "bg")}
      <div class="outro-wrap">
        <div class="intro-kicker reveal-auto">GRACIAS POR VER</div>
        <h1 class="intro-title reveal-auto">¡Cuídate y navega seguro!</h1>
        <div class="credits reveal-auto">{names}</div>
        <div class="intro-sub reveal-auto">Comparte este video con alguien que lo necesite.</div>
      </div>
    </section>'''
    return intro, outro


def build_captions():
    caps = []
    for sc in TL["escenas"]:
        for line in sc["lineas"]:
            for c in line["captions"]:
                dur = max(0.12, c["end"] - c["start"])
                caps.append(
                    f'<div class="cap clip" id="cap-{line["id"]}-{len(caps)}" data-start="{c["start"]:.3f}" data-duration="{dur:.3f}" '
                    f'data-track-index="60">{esc(c["text"])}</div>'
                )
    return "".join(caps)


def build_audio():
    return (f'<audio id="aud-mix" data-start="0.000" data-duration="{TL["duracion"]:.3f}" '
            f'data-track-index="10" data-volume="1" src="audio/mix.mp3"></audio>')


CSS = r'''
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1920px;height:1080px;overflow:hidden;background:#0b0d13;
  font-family:'Nunito','Segoe UI',system-ui,sans-serif;color:#1c2333}
#root{position:relative;width:1920px;height:1080px;overflow:hidden;background:#f8f3e9}
.scene{position:absolute;inset:0;overflow:hidden}
.scene .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform-origin:center}
.scene-inner{position:absolute;left:84px;top:150px;width:1160px;bottom:200px}
.kicker{font-size:20px;font-weight:900;letter-spacing:.2em;text-transform:uppercase;color:var(--accent);margin-bottom:16px;opacity:.95}
.scene-title{font-size:66px;font-weight:900;line-height:1.03;letter-spacing:-.025em;max-width:1120px;color:#1c2333}
.scene-title.sm{font-size:52px;line-height:1.06;max-width:1080px}
.lead{font-size:26px;line-height:1.42;color:#5c667a;font-weight:700;max-width:930px;margin-top:18px}
.reveal{opacity:0}
.brand{position:absolute;top:38px;left:84px;z-index:70;display:flex;align-items:center;gap:12px;
  background:#1c2333;color:#fff;border-radius:999px;padding:12px 22px;font-weight:900;font-size:20px;letter-spacing:.14em;
  box-shadow:0 12px 30px rgba(20,25,45,.22)}
.brand svg{color:#ffd166}
.scene-no{position:absolute;top:44px;right:84px;z-index:20;display:flex;align-items:baseline;gap:8px;font-weight:900;color:#1c2333;opacity:.9}
.scene-no b{font-size:30px;color:var(--accent)}
.scene-no span{font-size:18px;letter-spacing:.1em;opacity:.6}
#prog-wrap{position:absolute;top:0;left:0;width:100%;height:7px;background:rgba(28,35,51,.10);z-index:90}
#prog{height:100%;width:100%;background:linear-gradient(90deg,#5b5bd6,#10b981,#f5b21b,#ec4899);transform-origin:left center;transform:scaleX(0)}
.cast{position:absolute;right:72px;top:150px;width:468px;height:668px;background:#fff;border-radius:40px;
  box-shadow:0 30px 80px rgba(30,35,60,.16);padding:24px;overflow:hidden}
.live{position:absolute;top:22px;left:26px;z-index:5;display:flex;align-items:center;gap:9px;background:#fff2f2;color:#d92d20;
  border-radius:999px;padding:7px 14px;font-size:15px;font-weight:900;letter-spacing:.13em}
.live-dot{width:9px;height:9px;border-radius:50%;background:#e5484d}
.sp{position:absolute;left:24px;right:24px;top:70px;bottom:22px;display:flex;flex-direction:column}
.sp-photo{height:452px;border-radius:30px;overflow:hidden;display:grid;place-items:center;
  background:linear-gradient(165deg,color-mix(in srgb,var(--c) 12%,#fff),color-mix(in srgb,var(--c) 34%,#fff))}
.sp-photo img{width:100%;height:100%;object-fit:contain;transform:translateY(6px)}
.sp-meta{padding:16px 6px 0}
.sp-name{font-size:33px;font-weight:900;letter-spacing:-.01em}
.sp-role{font-size:18px;font-weight:700;color:#5c667a;margin-top:4px;line-height:1.25}
.group-grid{height:452px;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(2,1fr);gap:10px;padding:6px}
.mini{background:#f4efe4;border-radius:18px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:8px}
.mini img{width:100%;height:78%;object-fit:contain}
.mini span{font-size:16px;font-weight:800;color:#4a5366}

/* portada y cierre */
.card-scene .bg{opacity:.55}
.intro-wrap,.outro-wrap{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 160px}
.intro-logo{color:#5b5bd6;background:#fff;border-radius:34px;width:150px;height:150px;display:grid;place-items:center;box-shadow:0 24px 60px rgba(40,45,80,.16);margin-bottom:26px}
.intro-kicker{font-size:22px;font-weight:900;letter-spacing:.34em;color:#5b5bd6;margin-bottom:14px}
.intro-title{font-size:92px;line-height:1.02;font-weight:900;letter-spacing:-.03em}
.intro-sub{margin-top:22px;font-size:24px;font-weight:800;color:#5c667a}
.credits{display:grid;grid-template-columns:repeat(3,1fr);gap:14px 26px;margin-top:34px}
.credit{display:flex;align-items:center;gap:10px;background:#fff;border-radius:18px;padding:10px 14px;box-shadow:0 10px 24px rgba(30,35,60,.10);text-align:left}
.credit img{width:54px;height:64px;object-fit:contain}
.credit b{display:block;font-size:19px;line-height:1.1}
.credit span{display:block;font-size:15px;color:#5c667a;font-weight:700;margin-top:2px}

/* s1 */
.chips{display:flex;gap:14px;margin-top:30px;flex-wrap:wrap}
.chip{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid #e6ddcc;border-radius:999px;
  padding:12px 20px;font-size:21px;font-weight:800;box-shadow:0 8px 20px rgba(30,35,60,.07)}
.chip svg{color:var(--accent)}
.bubbles{position:absolute;inset:0;pointer-events:none}
.bubble{position:absolute;background:#fff;border-radius:26px;display:grid;place-items:center;box-shadow:0 18px 44px rgba(30,35,60,.12);color:#5b5bd6}
.bubble.b1{width:110px;height:110px;right:40px;top:120px;color:#ec4899}
.bubble.b2{width:96px;height:96px;right:250px;top:330px;color:#f59e0b}
.bubble.b3{width:100px;height:100px;right:60px;top:520px;color:#1f9fd1}
.bubble.b4{width:120px;height:120px;right:300px;top:600px;color:#10b981}

/* s2 */
.panel-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:34px}
.pcard{display:flex;align-items:center;gap:14px;background:#fff;border-radius:24px;padding:14px;border:1px solid #ece3d2;box-shadow:0 12px 30px rgba(30,35,60,.08)}
.pcard img{width:100px;height:120px;object-fit:contain;border-radius:16px;
  background:linear-gradient(165deg,color-mix(in srgb,var(--c) 12%,#fff),color-mix(in srgb,var(--c) 36%,#fff))}
.pcard b{display:block;font-size:20px;line-height:1.15}
.pcard span{display:block;font-size:16px;color:#5c667a;font-weight:700;margin-top:4px;line-height:1.25}

/* s3 */
.pillars{display:flex;gap:20px;margin-top:44px}
.pillar{flex:1;background:#fff;border-radius:28px;padding:30px 26px;box-shadow:0 16px 40px rgba(30,35,60,.09);border-top:7px solid var(--c)}
.pico{width:70px;height:70px;border-radius:22px;display:grid;place-items:center;color:var(--c);
  background:color-mix(in srgb,var(--c) 14%,#fff);margin-bottom:20px}
.pillar h3{font-size:28px;margin-bottom:8px}
.pillar p{font-size:18px;line-height:1.35;color:#5c667a;font-weight:700}

/* s4 */
.mail-wrap{display:flex;gap:20px;margin-top:32px;align-items:flex-start}
.mail{flex:1.55;background:#fff;border-radius:22px;box-shadow:0 16px 40px rgba(30,35,60,.10);overflow:hidden;border:1px solid #ece3d2}
.mail-top{display:flex;align-items:center;gap:8px;background:#f1ece0;padding:12px 16px}
.mail-title{margin-left:8px;font-size:15px;font-weight:900;letter-spacing:.08em;color:#6b7280;text-transform:uppercase}
.dot{width:12px;height:12px;border-radius:50%}.dot.r{background:#ff6b6b}.dot.y{background:#ffd166}.dot.g{background:#51cf66}
.mail-row{display:flex;justify-content:space-between;gap:12px;padding:13px 20px;border-bottom:1px solid #f2ecdf;font-size:18px;font-weight:700}
.mail-body{padding:20px;font-size:19px;line-height:1.5;color:#3a4256;font-weight:600}
.tag-red{background:#fff0f0;color:#d92d20;border-radius:8px;padding:4px 10px;font-size:15px;font-weight:900}
.fake-link{color:#d92d20;font-weight:900;text-decoration:underline}
.flags{flex:1;display:flex;flex-direction:column;gap:14px}
.flagcard{background:#fff;border-left:7px solid #e5484d;border-radius:18px;padding:16px 18px;box-shadow:0 12px 28px rgba(30,35,60,.08);font-weight:900;font-size:19px}
.flagcard span{display:block;font-weight:700;font-size:14px;color:#5c667a;margin-top:5px;line-height:1.3}

/* s5 */
.split{display:flex;gap:20px;margin-top:32px}
.win{flex:1.35;background:#fff;border-radius:22px;padding:20px;box-shadow:0 16px 40px rgba(30,35,60,.10)}
.win-top{font-size:15px;font-weight:900;letter-spacing:.12em;text-transform:uppercase;color:#6b7280;margin-bottom:14px}
.file{display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:14px;margin-bottom:10px;font-weight:800;font-size:19px}
.file.locked{background:#fff1f1;color:#b42318}
.fico{display:grid;place-items:center;color:#8a94a6}
.flock{margin-left:auto;color:#e5484d;display:grid;place-items:center}
.ransom{margin-top:16px;background:#1c2333;color:#ffd166;border-radius:16px;padding:16px 18px;font-weight:900;font-size:17px;display:flex;align-items:center;gap:10px}
.backup{flex:1;background:#0f2f26;color:#eafff5;border-radius:22px;padding:30px 26px}
.big-ico{width:110px;height:110px;border-radius:30px;background:rgba(126,240,190,.14);color:#7ef0be;display:grid;place-items:center;margin-bottom:18px}
.backup h3{font-size:30px;margin-bottom:10px}
.backup p{font-size:18px;line-height:1.4;font-weight:700;color:#bfe9d8}
.ok{margin-top:22px;display:flex;align-items:center;gap:10px;color:#7ef0be;font-weight:900;font-size:19px}

/* s6 */
.pass-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:30px}
.pass-card{background:#fff;border-radius:22px;padding:22px;box-shadow:0 14px 34px rgba(30,35,60,.09)}
.pass-card label{font-size:14px;font-weight:900;letter-spacing:.12em;text-transform:uppercase;color:#8a94a6}
.pfield{display:flex;justify-content:space-between;align-items:center;margin-top:12px;background:#f6f3ea;border-radius:14px;padding:14px 18px;
  font-family:Consolas,ui-monospace,monospace;font-size:26px;font-weight:800;letter-spacing:.02em}
.eye{color:#8a94a6;display:grid;place-items:center}
.meter{display:flex;gap:6px;margin-top:14px}
.meter i{height:10px;flex:1;border-radius:6px;background:#e6ddcc}
.bad .meter i:first-child{background:#e5484d}
.good .meter i{background:#10b981}
.meter-label{font-size:15px;font-weight:800;color:#5c667a;margin-top:9px}
.twofa{grid-column:1/-1;display:flex;align-items:center;gap:18px;background:#1c2333;color:#fff;border-radius:22px;padding:20px 24px}
.twofa-ico{width:56px;height:56px;border-radius:16px;background:rgba(255,209,102,.15);color:#ffd166;display:grid;place-items:center}
.twofa b{display:block;font-size:21px}
.twofa span{display:block;font-size:15px;color:#b9c0cf;font-weight:700;margin-top:2px}
.code{margin-left:auto;font-family:Consolas,monospace;font-size:28px;font-weight:900;letter-spacing:.28em;color:#ffd166}

/* s7 */
.stats{display:flex;gap:20px;margin-top:34px;align-items:stretch}
.bigstat{width:370px;background:#1c2333;color:#fff;border-radius:26px;padding:30px}
.bigstat .big-ico{width:100px;height:100px;background:rgba(255,209,102,.14);color:#ffd166;margin-bottom:16px}
.bignum{font-size:62px;font-weight:900;color:#ffd166;line-height:1;letter-spacing:-.02em}
.biglab{font-size:17px;font-weight:700;color:#c3cad8;margin-top:10px;line-height:1.3}
.bars{flex:1;background:#fff;border-radius:26px;padding:26px;box-shadow:0 16px 40px rgba(30,35,60,.10)}
.bars-title{font-size:17px;font-weight:900;letter-spacing:.1em;text-transform:uppercase;color:#6b7280;margin-bottom:18px}
.bar{margin-bottom:15px}
.bar .lab{display:flex;justify-content:space-between;font-size:18px;font-weight:800;margin-bottom:6px}
.track{height:16px;background:#efe8d9;border-radius:999px;overflow:hidden}
.fill{height:100%;border-radius:999px}
.note{font-size:15px;color:#8a94a6;font-weight:700;margin-top:6px}

/* s8 */
.checklist{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:34px}
.check{display:flex;align-items:center;gap:14px;background:#fff;border-radius:18px;padding:18px 20px;font-size:20px;font-weight:800;
  box-shadow:0 12px 30px rgba(30,35,60,.08);opacity:0}
.num{width:34px;height:34px;border-radius:50%;background:#1c2333;color:#fff;display:grid;place-items:center;font-size:16px;font-weight:900;flex:0 0 auto}
.check-ico{color:#10b981;display:grid;place-items:center;flex:0 0 auto}
.gold-rule{margin-top:22px;background:#fff7e0;border:2px dashed #f0c96a;border-radius:18px;padding:16px 22px;font-size:20px;font-weight:900;
  color:#8a6a10;display:flex;align-items:center;gap:10px}

/* s9 */
.qa{display:flex;gap:20px;margin-top:40px}
.qcard{flex:1;background:#fff;border-radius:26px;padding:28px;box-shadow:0 16px 40px rgba(30,35,60,.10);position:relative}
.qmark{width:62px;height:62px;border-radius:50%;background:#ec4899;color:#fff;display:grid;place-items:center;font-size:34px;font-weight:900;margin-bottom:16px}
.qcard h3{font-size:26px;line-height:1.15;margin-bottom:10px}
.qcard p{font-size:18px;line-height:1.4;color:#5c667a;font-weight:700}
.qtag{margin-top:16px;display:inline-flex;align-items:center;gap:8px;background:#f4efe4;border-radius:999px;padding:8px 14px;font-size:16px;font-weight:900;color:#4a5366}

/* s10 */
.finale-cast{display:flex;gap:14px;margin-top:34px}
.fmini{background:#fff;border-radius:20px;padding:10px;box-shadow:0 12px 30px rgba(30,35,60,.09);text-align:center;width:150px}
.fmini img{width:100%;height:150px;object-fit:contain}
.fmini span{display:block;font-size:16px;font-weight:900;margin-top:2px}
.cta{margin-top:34px;display:inline-flex;align-items:center;gap:12px;background:#1c2333;color:#ffd166;border-radius:999px;padding:16px 28px;font-size:22px;font-weight:900}

/* subtitulos */
#caps{position:absolute;inset:0;z-index:80;pointer-events:none}
.cap{position:absolute;left:50%;bottom:54px;transform:translateX(-50%);max-width:1440px;background:rgba(17,22,35,.88);
  color:#fff;font-size:37px;line-height:1.24;font-weight:800;text-align:center;padding:16px 34px;border-radius:20px;
  box-shadow:0 18px 50px rgba(0,0,0,.28)}
'''

JS = r'''
const TL = __TIMELINE__;
const tl = gsap.timeline({paused:true});
window.__timelines = window.__timelines || {};
window.__timelines["main"] = tl;

tl.fromTo('#prog',{scaleX:0},{scaleX:1,duration:TL.duracion,ease:'none'},0);

document.querySelectorAll('.scene').forEach(scEl => {
  const id = scEl.id.replace('sc-','');
  const sc = TL.escenas.find(x => x.id === id);
  if (!sc) {
    tl.fromTo(scEl.querySelectorAll('.reveal-auto'),{opacity:0,y:34},{opacity:1,y:0,duration:.8,stagger:.14,ease:'power3.out'},0.25);
    const bg = scEl.querySelector('.bg');
    if (bg) tl.fromTo(bg,{scale:1.08},{scale:1,duration:Math.max(1,parseFloat(scEl.dataset.duration)||4),ease:'none'},0);
    return;
  }
  const inner = scEl.querySelector('.scene-inner');
  tl.fromTo(inner,{opacity:0,y:26},{opacity:1,y:0,duration:.7,ease:'power3.out'},Math.max(0,sc.start-0.25));
  tl.fromTo(scEl.querySelectorAll('.reveal'),{opacity:0,y:30,scale:.97},{opacity:1,y:0,scale:1,duration:.55,stagger:.09,ease:'back.out(1.5)'},Math.max(0,sc.start-0.12));
  const bg = scEl.querySelector('.bg');
  if (bg) tl.fromTo(bg,{scale:1.06},{scale:1,duration:Math.max(1,sc.end-sc.start),ease:'none'},sc.start);

  scEl.querySelectorAll('.bubble').forEach((b,i)=>{
    const d = 1.6 + i*0.2;
    const reps = Math.max(1, Math.ceil((sc.end - sc.start) / d));
    tl.to(b,{y:-16,duration:d,ease:'sine.inOut',yoyo:true,repeat:reps},sc.start+0.6+i*0.15);
  });

  let prev = sc.lineas[0].quien;
  sc.lineas.forEach((l,i)=>{
    if (i>0 && l.quien !== prev) {
      tl.to(scEl.querySelectorAll('.sp'),{opacity:0,y:14,duration:.3,ease:'power2.in'},l.start-0.34);
      tl.fromTo(scEl.querySelector('#sp-'+l.quien),{opacity:0,y:18},{opacity:1,y:0,duration:.42,ease:'power3.out'},l.start-0.14);
    }
    prev = l.quien;
    scEl.querySelectorAll('[data-at="'+l.id+'"]').forEach(el=>{
      tl.fromTo(el,{opacity:0,y:22,scale:.97},{opacity:1,y:0,scale:1,duration:.55,ease:'back.out(1.4)'},l.start+0.05);
    });
  });
});

tl.seek(0);
'''


def build_html():
    intro, outro = build_intro_outro()
    root_duration = TL["duracion"]
    js = JS.replace("__TIMELINE__", json.dumps(TL, ensure_ascii=False))
    return f'''<!doctype html>
<html lang="es" data-resolution="landscape">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1920, height=1080">
<title>{esc(G["titulo"])}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{root_duration:.3f}"
     data-width="1920" data-height="1080" data-fps="24">
{intro}
{build_scenes()}
{outro}
<div class="brand">{ico("shield", 28)} CIBER AULA</div>
<div id="caps">{build_captions()}</div>
<div id="prog-wrap"><div id="prog"></div></div>
{build_audio()}
</div>
<script>{js}</script>
</body>
</html>
'''


if __name__ == "__main__":
    (VIDEO / "index.html").write_text(build_html(), encoding="utf-8")
    print("index.html generado:", (VIDEO / "index.html").stat().st_size, "bytes")
