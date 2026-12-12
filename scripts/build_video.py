# -*- coding: utf-8 -*-
"""Construye index.html (composicion HyperFrames) del foro de contenidos.

Portada informativa + 7 escenas + cierre. Usa las caricaturas PNG de
personajes/caricaturas y los fondos de video/assets/bg.
"""
import json, pathlib, shutil, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
VIDEO = ROOT / "video"
TL = json.loads((VIDEO / "timeline.json").read_text(encoding="utf-8"))
G = json.loads((ROOT / "guion" / "guion.json").read_text(encoding="utf-8"))
P = G["personajes"]
EV = G["evento"]

# copia de retratos al proyecto de video
src = ROOT / "personajes" / "caricaturas"
dst = VIDEO / "assets" / "caricaturas"
dst.mkdir(parents=True, exist_ok=True)
for png in src.glob("*.png"):
    shutil.copy2(png, dst / png.name)

ACCENT = {
    "s1": "#f59e0b", "s2": "#0ea5e9", "s3": "#10b981", "s4": "#ec4899",
    "s5": "#a855f7", "s6": "#f59e0b", "s7": "#6366f1",
}
BG = {
    "s1": "aula", "s2": "abstract", "s3": "abstract", "s4": "abstract",
    "s5": "abstract", "s6": "aula", "s7": "aula",
}
CAST = {
    "s1": ["ruth", "voz", "victoria"],
    "s2": ["alfredo", "ruth", "victoria"],
    "s3": ["enma", "ruth", "victoria"],
    "s4": ["yesy", "ruth", "victoria"],
    "s5": ["maria", "ruth", "victoria"],
    "s6": ["ruth", "victoria", "alfredo", "enma", "yesy", "maria", "todos"],
    "s7": ["voz", "ruth", "victoria"],
}
ORDER = ["victoria", "alfredo", "enma", "yesy", "maria", "ruth"]

ICONS = {
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
    "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.5 2.5L16 9.5"/>',
    "heart": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.6l-1-1a5.5 5.5 0 1 0-7.8 7.8l1 1L12 21l7.8-7.6 1-1a5.5 5.5 0 0 0 0-7.8z"/>',
    "phone": '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M10 18h4"/>',
    "alert": '<path d="M12 3l9.5 17h-19z"/><path d="M12 9v5M12 17.5h.01"/>',
    "users": '<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0"/><path d="M16 4.5a4 4 0 0 1 0 7M18 14a7 7 0 0 1 4 7"/>',
    "spark": '<path d="M12 2l2.2 6.8L21 11l-6.8 2.2L12 20l-2.2-6.8L3 11l6.8-2.2z"/>',
    "eye": '<path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/>',
    "lock": '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a15 15 0 0 1 0 18M12 3a15 15 0 0 0 0 18"/>',
    "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
}


def ico(name, size=28):
    return (f'<svg class="ico" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def esc(t):
    return html.escape(t, quote=False)


def img_tag(path, cls="", alt="", extra=""):
    return f'<img class="{cls}" src="{path}" alt="{esc(alt)}"{extra}>'


def bg_tag(path):
    return img_tag(path, "bg", "", ' data-layout-allow-overflow="true"')


def portrait(key, cls=""):
    p = P[key]
    return img_tag(f"assets/{p['foto']}", cls, p["nombre"])


def speaker_card(key, first, hidden_group=False):
    p = P[key]
    op = 1 if key == first else 0
    if key == "voz":
        return (
            f'<div class="sp sp-voz" id="sp-voz" style="opacity:{op};--c:{p["color"]}">'
            f'<div class="voz-art"><span class="voz-ring"></span>{ico("phone", 78)}'
            f'<b>ENTRANTE</b></div>'
            f'<div class="sp-meta"><div class="sp-name">Voz en off</div>'
            f'<div class="sp-role">Llamada fraudulenta</div></div></div>'
        )
    if key == "todos":
        minis = "".join(
            f'<div class="mini">{portrait(k)}<span>{esc(P[k]["nombre"].split()[0])}</span></div>'
            for k in ["alfredo", "enma", "yesy", "maria"]
        )
        return (
            f'<div class="sp group" id="sp-todos" style="opacity:{op}">'
            f'<div class="group-grid">{minis}</div>'
            f'<div class="sp-meta"><div class="sp-name">Los cuatro expositores</div>'
            f'<div class="sp-role">Todos a la vez</div></div></div>'
        )
    return (
        f'<div class="sp" id="sp-{key}" style="opacity:{op};--c:{p["color"]}">'
        f'<div class="sp-photo">{portrait(key)}</div>'
        f'<div class="sp-meta"><div class="sp-name">{esc(p["nombre"])}</div>'
        f'<div class="sp-role">{esc(p["rol"])}</div></div></div>'
    )


def cast_panel(sc):
    first = sc["lineas"][0]["quien"]
    cards = "".join(speaker_card(k, first) for k in CAST[sc["id"]])
    return ('<aside class="cast"><div class="live"><span class="live-dot"></span>EN VIVO</div>'
            + cards + "</aside>")


POINT_DESC = {
    "s2": ["Se memorizan: el número oficial del banco.",
           "Se comprenden: amenaza no es lo mismo que vulnerabilidad.",
           "Sostienen la disciplina: defensa en profundidad."],
    "s3": ["Cuelga y verifica el número oficial.",
           "No comparte códigos ni datos personales.",
           "Reporta el intento a la entidad y al equipo de seguridad."],
    "s4": ["Orientan el juicio: integridad y respeto.",
           "Predisponen la conducta de forma estable.",
           "Regulan el protocolo y la privacidad."],
    "s5": ["Nombrar lo que siento: miedo, prisa, vergüenza.",
           "Regular el miedo con una pausa consciente.",
           "Pedir ayuda sin miedo al juicio de los demás."],
}
POINT_ICON = {"s2": ["book", "book", "shield"], "s3": ["phone", "lock", "alert"],
              "s4": ["heart", "check", "shield"], "s5": ["heart", "spark", "users"]}
QUOTE = {
    "s2": "«Repetir no es comprender.»",
    "s3": "«A hacer se aprende haciendo.»",
    "s4": "«Las actitudes se infieren de lo que la persona dice y hace.»",
    "s5": "«Esa pausa puede ser la diferencia entre dictar el código y colgar.»",
}
SUB = {
    "s1": "Una llamada urgente abre el foro.",
    "s2": "El saber qué: hechos, conceptos y principios.",
    "s3": "El saber hacer: procedimientos que se entrenan.",
    "s4": "El saber ser: valores, actitudes y normas.",
    "s5": "Sentir y convivir: la emoción también se educa.",
    "s6": "Una sola actividad, cuatro miradas.",
    "s7": "Saber, hacer, valorar y respirar.",
}


def call_card(timer, label="Llamada entrante", meta="Banco · número desconocido"):
    return (f'<div class="call-card"><div class="call-ico">{ico("phone", 34)}'
            f'<span class="call-wave"></span></div>'
            f'<div class="call-txt"><b>{label}</b><span>{meta}</span></div>'
            f'<div class="timer">{timer}</div></div>')


def point_cards(sc):
    icons = POINT_ICON[sc["id"]]
    desc = POINT_DESC[sc["id"]]
    cards = "".join(
        f'<div class="point-card reveal" style="--c:{ACCENT[sc["id"]]}">'
        f'<div class="p-ico">{ico(icons[i], 26)}</div>'
        f'<h3>{esc(t)}</h3><p>{esc(desc[i])}</p></div>'
        for i, t in enumerate(sc["puntos"])
    )
    return f'<div class="point-grid">{cards}</div>'


def s1_body(sc):
    chips = "".join(f'<span class="chip reveal">{ico("alert", 20)} {esc(t)}</span>'
                    for t in sc["puntos"])
    return (f'<div class="call-wrap reveal">{call_card("05:00")}</div>'
            f'<p class="lead reveal">Una voz urgente pide un código. El miedo empuja a obedecer; la formación debe dar una pausa.</p>'
            f'<div class="chips">{chips}</div>')


def s2_body(sc):
    return point_cards(sc) + f'<div class="quote reveal">{QUOTE["s2"]} <span>Pozo y Coll</span></div>'


def s3_body(sc):
    steps = "".join(
        f'<div class="step reveal" style="--c:{ACCENT["s3"]}"><span class="num">{i+1}</span>'
        f'<div><b>{esc(t)}</b><p>{esc(POINT_DESC["s3"][i])}</p></div></div>'
        for i, t in enumerate(sc["puntos"])
    )
    return (f'<div class="flow">{steps}</div>'
            f'<div class="quote reveal">{QUOTE["s3"]} <span>Lobo (2025) · Malavé (2020)</span></div>')


def s4_body(sc):
    return point_cards(sc) + f'<div class="quote reveal">{QUOTE["s4"]} <span>Zabala (2000)</span></div>'


def s5_body(sc):
    return (f'<div class="breath-wrap reveal"><div class="breath"><span>Inhala</span></div>'
            f'<div class="breath-txt"><b>Una pausa antes de responder</b>'
            f'<span>Reconocer la emoción es el primer paso para regularla.</span></div></div>'
            + point_cards(sc) + f'<div class="quote reveal">{QUOTE["s5"]} <span>Bisquerra (2009)</span></div>')


def s6_body(sc):
    answers = [
        ("alfredo", "Conceptos", "Sin conceptos, no reconoce la estafa."),
        ("enma", "Procedimiento", "Sin procedimiento, no sabe qué hacer."),
        ("yesy", "Actitudes", "Sin actitudes, puede dañar con lo aprendido."),
        ("maria", "Emociones", "Sin manejo emocional, el miedo gana."),
    ]
    cards = "".join(
        f'<div class="mini-answer reveal" style="--c:{P[k]["color"]}">{portrait(k)}'
        f'<div><b>{esc(t)}</b><p>{esc(d)}</p></div></div>'
        for k, t, d in answers
    )
    return (f'<div class="answers">{cards}</div>'
            f'<div class="rubric reveal">{ico("check", 28)} Una buena actividad + una rúbrica que mire saber, hacer, valorar y sentir.</div>')


def s7_body(sc):
    words = "".join(
        f'<div class="word reveal" style="--c:{ACCENT["s7"]}"><span>{i+1:02d}</span><b>{esc(t)}</b></div>'
        for i, t in enumerate(sc["puntos"])
    )
    return (f'<div class="call-wrap reveal">{call_card("04:30", "Vuelve a sonar", "La misma voz · otra vez")}</div>'
            f'<div class="words">{words}</div>')


BODY = {"s1": s1_body, "s2": s2_body, "s3": s3_body, "s4": s4_body,
        "s5": s5_body, "s6": s6_body, "s7": s7_body}


def scene_html(sc, idx):
    return (
        f'<section class="scene clip" id="sc-{sc["id"]}" data-start="{sc["start"]:.3f}" '
        f'data-duration="{sc["end"]-sc["start"]:.3f}" data-track-index="0" '
        f'style="--accent:{ACCENT[sc["id"]]}">'
        f'{bg_tag(f"assets/bg/{BG[sc["id"]]}.svg")}'
        f'<div class="scene-no"><b>{idx:02d}</b><span>/ {len(TL["escenas"]):02d}</span></div>'
        f'<div class="scene-inner"><div class="kicker">{idx:02d} · {esc(sc.get("kicker", sc["titulo"]))}</div>'
        f'<h2 class="scene-title sm">{esc(sc["titulo"])}</h2>'
        f'<p class="lead">{esc(SUB[sc["id"]])}</p>'
        f'{BODY[sc["id"]](sc)}'
        f'<div class="stage-note">{ico("spark", 18)} {esc(sc.get("nota", ""))}</div>'
        f'</div>{cast_panel(sc)}</section>'
    )


def build_intro():
    d = TL["intro"]
    roles = "".join(
        f'<div class="role reveal-auto">{portrait(k)}'
        f'<div><b>{esc(P[k]["nombre"])}</b><span>{esc(P[k]["rol"])}</span></div></div>'
        for k in ORDER
    )
    return f'''
    <section class="scene clip card-scene intro-scene" id="sc-intro" data-start="0.000"
             data-duration="{d:.3f}" data-track-index="0" style="--accent:#5b5bd6">
      {bg_tag("assets/bg/abstract.svg")}
      <div class="intro-top">FUNDAUPN · DIPLOMADO DE DOCENCIA UNIVERSITARIA</div>
      <div class="intro-main">
        <div class="intro-left">
          <div class="intro-kicker reveal-auto">UNIDAD 2</div>
          <h1 class="intro-title reveal-auto">Los tipos de<br>contenidos de<br>aprendizaje</h1>
          <div class="intro-sub reveal-auto">Foro académico · Aplicación en ciberseguridad</div>
          <div class="event reveal-auto">
            <div class="ev-row"><b>Módulo</b><span>Planificación Pedagógica y Estrategias Didácticas en Educación Superior</span></div>
            <div class="ev-row two"><div><b>Docente</b><span>Dr. Gustavo González</span></div>
            <div><b>Fecha</b><span>{esc(EV["fecha"])}</span></div></div>
          </div>
        </div>
        <div class="intro-right reveal-auto">
          <div class="roles-title">Integrantes y roles</div>
          <div class="role-grid">{roles}</div>
        </div>
      </div>
      <div class="intro-foot reveal-auto">Foro académico · {esc(EV["duracion"])} · FUNDAUPN</div>
      <div class="start-wrap reveal-auto"><div class="start-btn">{ico("phone", 26)} Comenzar</div>
        <div class="cursor">▶</div><div class="ripple"></div></div>
      <div class="intro-fade"></div>
    </section>'''


def build_outro():
    last = TL["escenas"][-1]
    start = last["end"]
    dur = TL["duracion"] - start
    minis = "".join(
        f'<div class="outro-person reveal-auto">{portrait(k)}'
        f'<b>{esc(P[k]["nombre"])}</b><span>{esc(P[k]["rol"])}</span></div>'
        for k in ORDER
    )
    return f'''
    <section class="scene clip card-scene" id="sc-outro" data-start="{start:.3f}"
             data-duration="{dur:.3f}" data-track-index="0" style="--accent:#5b5bd6">
      {bg_tag("assets/bg/cierre.svg")}
      <div class="outro-wrap">
        <div class="intro-kicker reveal-auto">GRACIAS POR ACOMPAÑARNOS</div>
        <h1 class="outro-title reveal-auto">Saber, hacer,<br>valorar y sentir</h1>
        <p class="outro-lead reveal-auto">Cuatro preguntas para planificar una clase que forme personas, no solo resultados.</p>
        <div class="outro-grid">{minis}</div>
        <div class="outro-foot reveal-auto">{esc(EV["diplomado"])} · {esc(EV["unidad"])}</div>
      </div>
    </section>'''


def build_captions():
    flat = [c for sc in TL["escenas"] for line in sc["lineas"] for c in line["captions"]]
    caps = []
    for i, c in enumerate(flat):
        end = c["end"]
        if i + 1 < len(flat):
            end = min(end, flat[i + 1]["start"] - 0.02)
        end = max(c["start"] + 0.10, end)
        caps.append(
            f'<div class="cap clip" id="cap-{i}" '
            f'data-start="{c["start"]:.3f}" data-duration="{end - c["start"]:.3f}" '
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
.scene-inner{position:absolute;left:84px;top:118px;width:1120px;bottom:190px}
.kicker{font-size:19px;font-weight:900;letter-spacing:.18em;text-transform:uppercase;color:var(--accent);margin-bottom:10px;opacity:.95}
.scene-title{font-size:62px;font-weight:900;line-height:1.03;letter-spacing:-.025em;max-width:1120px;color:#1c2333}
.scene-title.sm{font-size:50px;line-height:1.05;max-width:1080px}
.lead{font-size:23px;line-height:1.35;color:#5c667a;font-weight:700;max-width:980px;margin-top:8px}
.reveal{opacity:0}
.brand{position:absolute;top:34px;left:84px;z-index:70;display:flex;align-items:center;gap:12px;
  background:#1c2333;color:#fff;border-radius:999px;padding:11px 20px;font-weight:900;font-size:18px;letter-spacing:.12em;
  box-shadow:0 12px 30px rgba(20,25,45,.22)}
.brand svg{color:#ffd166}
.scene-no{position:absolute;top:38px;right:84px;z-index:20;display:flex;align-items:baseline;gap:8px;font-weight:900;color:#1c2333;opacity:.9}
.scene-no b{font-size:28px;color:var(--accent)}
.scene-no span{font-size:17px;letter-spacing:.1em;opacity:.6}
#prog-wrap{position:absolute;top:0;left:0;width:100%;height:7px;background:rgba(28,35,51,.10);z-index:90}
#prog{height:100%;width:100%;background:linear-gradient(90deg,#5b5bd6,#10b981,#f5b21b,#ec4899);transform-origin:left center;transform:scaleX(0)}

/* panel de participantes */
.cast{position:absolute;right:64px;top:118px;width:470px;height:700px;background:#fff;border-radius:38px;
  box-shadow:0 30px 80px rgba(30,35,60,.16);padding:22px;overflow:hidden}
.live{position:absolute;top:20px;left:24px;z-index:5;display:flex;align-items:center;gap:9px;background:#fff2f2;color:#d92d20;
  border-radius:999px;padding:7px 14px;font-size:14px;font-weight:900;letter-spacing:.13em}
.live-dot{width:9px;height:9px;border-radius:50%;background:#e5484d}
.sp{position:absolute;left:22px;right:22px;top:64px;bottom:20px;display:flex;flex-direction:column}
.sp-photo{height:440px;border-radius:28px;overflow:hidden;display:grid;place-items:center;
  background:linear-gradient(165deg,color-mix(in srgb,var(--c) 12%,#fff),color-mix(in srgb,var(--c) 34%,#fff))}
.sp-photo img{width:100%;height:100%;object-fit:cover;object-position:center 28%}
.sp-meta{padding:14px 6px 0}
.sp-name{font-size:31px;font-weight:900;letter-spacing:-.01em;line-height:1.1}
.sp-role{font-size:17px;font-weight:700;color:#5c667a;margin-top:5px;line-height:1.25}
.group-grid{height:440px;display:grid;grid-template-columns:repeat(2,1fr);grid-template-rows:repeat(2,1fr);gap:10px;padding:6px}
.mini{background:#f4efe4;border-radius:18px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:8px}
.mini img{width:100%;height:80%;object-fit:cover;object-position:center 25%;border-radius:12px}
.mini span{font-size:15px;font-weight:800;color:#4a5366}
.sp-voz .voz-art{height:440px;border-radius:28px;background:#1c2333;color:#ff8a80;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;position:relative;overflow:hidden}
.voz-art b{font-size:15px;letter-spacing:.28em;color:#ffb4ab}
.voz-ring{position:absolute;width:210px;height:210px;border:3px solid rgba(255,138,128,.45);border-radius:50%}
.voz-ring:after{content:'';position:absolute;inset:-42px;border:2px solid rgba(255,138,128,.22);border-radius:50%}

/* tarjetas de contenido */
.point-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:20px}
.point-card{background:#fff;border-radius:22px;padding:18px 18px 16px;box-shadow:0 14px 34px rgba(30,35,60,.09);
  border-top:6px solid var(--c);min-height:190px}
.p-ico{width:52px;height:52px;border-radius:16px;display:grid;place-items:center;color:var(--c);
  background:color-mix(in srgb,var(--c) 14%,#fff);margin-bottom:12px}
.point-card h3{font-size:19px;line-height:1.15;margin-bottom:7px}
.point-card p{font-size:14.5px;line-height:1.32;color:#5c667a;font-weight:700}
.quote{margin-top:16px;background:#fff;border-left:7px solid var(--accent);border-radius:16px;
  padding:13px 18px;font-size:19px;font-weight:900;color:#2b3346;box-shadow:0 10px 26px rgba(30,35,60,.07)}
.quote span{display:block;font-size:14px;color:#7b8498;font-weight:800;margin-top:4px}
.stage-note{position:absolute;left:0;bottom:-8px;display:inline-flex;align-items:center;gap:8px;
  background:rgba(255,255,255,.82);border:1px solid #e6ddcc;border-radius:999px;padding:8px 15px;
  font-size:15px;font-weight:800;color:#5c667a;max-width:1000px}
.stage-note svg{color:var(--accent);flex:0 0 auto}

/* apertura y cierre */
.call-wrap{margin-top:16px;max-width:760px}
.call-card{display:flex;align-items:center;gap:16px;background:#1c2333;color:#fff;border-radius:22px;padding:16px 22px;
  box-shadow:0 18px 40px rgba(20,25,45,.22)}
.call-ico{width:58px;height:58px;border-radius:18px;background:#3a1f24;color:#ff8a80;display:grid;place-items:center;position:relative;flex:0 0 auto}
.call-wave{position:absolute;inset:-6px;border:2px solid rgba(255,138,128,.45);border-radius:22px}
.call-txt{display:flex;flex-direction:column;line-height:1.2}
.call-txt b{font-size:20px}
.call-txt span{font-size:14px;color:#b9c0cf;font-weight:700;margin-top:3px}
.timer{margin-left:auto;font-family:Consolas,monospace;font-size:30px;font-weight:900;letter-spacing:.12em;color:#ffd166}
.chips{display:flex;gap:12px;margin-top:18px;flex-wrap:wrap}
.chip{display:flex;align-items:center;gap:9px;background:#fff;border:1px solid #e6ddcc;border-radius:999px;
  padding:10px 18px;font-size:18px;font-weight:800;box-shadow:0 8px 20px rgba(30,35,60,.07)}
.chip svg{color:#e5484d}

/* procedimiento */
.flow{display:flex;gap:12px;margin-top:20px}
.step{flex:1;background:#fff;border-radius:22px;padding:18px;box-shadow:0 14px 34px rgba(30,35,60,.09);
  border-top:6px solid var(--c);position:relative}
.step .num{width:34px;height:34px;border-radius:50%;background:#1c2333;color:#fff;display:grid;place-items:center;
  font-size:15px;font-weight:900;margin-bottom:10px}
.step b{font-size:18px;line-height:1.15}
.step p{font-size:13.5px;line-height:1.3;color:#5c667a;font-weight:700;margin-top:6px}

/* respiración */
.breath-wrap{display:flex;align-items:center;gap:18px;margin-top:16px;background:#fff;border-radius:22px;padding:14px 20px;
  box-shadow:0 12px 30px rgba(30,35,60,.08)}
.breath{width:78px;height:78px;border-radius:50%;background:color-mix(in srgb,#a855f7 16%,#fff);
  border:3px solid #a855f7;display:grid;place-items:center;color:#7c3aed;font-weight:900;font-size:14px;flex:0 0 auto}
.breath-txt b{display:block;font-size:18px}
.breath-txt span{display:block;font-size:14px;color:#5c667a;font-weight:700;margin-top:3px}

/* preguntas */
.answers{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:18px}
.mini-answer{display:flex;align-items:center;gap:12px;background:#fff;border-radius:20px;padding:10px 14px;
  box-shadow:0 12px 28px rgba(30,35,60,.08);border-left:6px solid var(--c)}
.mini-answer img{width:66px;height:66px;border-radius:14px;object-fit:cover;object-position:center 25%;flex:0 0 auto}
.mini-answer b{display:block;font-size:17px}
.mini-answer p{font-size:13.5px;line-height:1.28;color:#5c667a;font-weight:700;margin-top:2px}
.rubric{margin-top:16px;display:flex;align-items:center;gap:12px;background:#1c2333;color:#ffd166;border-radius:18px;
  padding:14px 20px;font-size:17px;font-weight:900}

/* cierre */
.words{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:16px}
.word{background:#fff;border-radius:20px;padding:16px;box-shadow:0 14px 34px rgba(30,35,60,.09);border-top:6px solid var(--c)}
.word span{font-size:13px;font-weight:900;color:#8a94a6;letter-spacing:.12em}
.word b{display:block;font-size:25px;line-height:1.1;margin-top:6px}

/* portada */
.card-scene .bg{opacity:.55}
.intro-scene .bg{opacity:.42}
.intro-top{position:absolute;top:40px;right:84px;left:auto;font-size:18px;font-weight:900;letter-spacing:.22em;color:#5b5bd6;text-align:right}
.intro-main{position:absolute;left:84px;right:84px;top:88px;bottom:112px;display:grid;grid-template-columns:1.08fr .92fr;gap:36px}
.intro-kicker{font-size:20px;font-weight:900;letter-spacing:.3em;color:#5b5bd6;margin-bottom:8px}
.intro-title{font-size:72px;line-height:1.0;font-weight:900;letter-spacing:-.03em}
.intro-sub{margin-top:14px;font-size:22px;font-weight:800;color:#5c667a}
.event{margin-top:18px;background:#fff;border-radius:20px;padding:16px 20px;box-shadow:0 16px 40px rgba(30,35,60,.10);max-width:640px}
.ev-row{display:block}
.ev-row.two{display:flex;gap:34px;margin-top:10px;padding-top:10px;border-top:1px solid #eee4d3}
.ev-row b{display:block;font-size:13px;font-weight:900;letter-spacing:.12em;text-transform:uppercase;color:#8a94a6}
.ev-row span{display:block;font-size:16px;font-weight:800;line-height:1.25;margin-top:3px}
.intro-right{background:#fff;border-radius:28px;padding:20px;box-shadow:0 22px 60px rgba(30,35,60,.13);align-self:start}
.roles-title{font-size:15px;font-weight:900;letter-spacing:.16em;text-transform:uppercase;color:#8a94a6;margin-bottom:10px}
.role-grid{display:grid;grid-template-columns:1fr 1fr;gap:9px}
.role{display:flex;align-items:center;gap:10px;background:#faf6ed;border-radius:16px;padding:8px 10px;min-height:82px}
.role img{width:58px;height:58px;border-radius:12px;object-fit:cover;object-position:center 25%;flex:0 0 auto}
.role b{display:block;font-size:16px;line-height:1.1}
.role span{display:block;font-size:11.5px;line-height:1.2;color:#5c667a;font-weight:700;margin-top:2px}
.intro-foot{position:absolute;left:84px;bottom:44px;font-size:17px;font-weight:800;color:#6b7280;letter-spacing:.06em}
.start-wrap{position:absolute;right:96px;bottom:40px;display:flex;align-items:center;gap:10px}
.start-btn{display:flex;align-items:center;gap:10px;background:#5b5bd6;color:#fff;border-radius:999px;
  padding:15px 30px;font-size:21px;font-weight:900;box-shadow:0 16px 36px rgba(91,91,214,.35)}
.start-btn svg{color:#ffd166}
.cursor{font-size:26px;color:#1c2333;transform:rotate(-18deg)}
.ripple{position:absolute;right:150px;bottom:24px;width:24px;height:24px;border:3px solid #5b5bd6;border-radius:50%;opacity:0}
.intro-fade{position:absolute;inset:0;background:#f8f3e9;opacity:0;pointer-events:none}

/* cierre */
.outro-wrap{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 120px}
.outro-title{font-size:74px;line-height:1.03;font-weight:900;letter-spacing:-.03em}
.outro-lead{margin-top:12px;font-size:22px;font-weight:800;color:#5c667a;max-width:900px}
.outro-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px 16px;margin-top:24px;max-width:1000px}
.outro-person{display:flex;align-items:center;gap:10px;background:#fff;border-radius:16px;padding:8px 12px;text-align:left;
  box-shadow:0 10px 24px rgba(30,35,60,.10)}
.outro-person img{width:52px;height:52px;border-radius:10px;object-fit:cover;object-position:center 25%;flex:0 0 auto}
.outro-person b{display:block;font-size:15px;line-height:1.1}
.outro-person span{display:block;font-size:11.5px;color:#5c667a;font-weight:700;margin-top:1px;line-height:1.2}
.outro-foot{margin-top:18px;font-size:15px;font-weight:800;color:#7b8498}

/* subtitulos */
#caps{position:absolute;inset:0;z-index:80;pointer-events:none}
.cap{position:absolute;left:50%;bottom:42px;transform:translateX(-50%);max-width:1460px;background:rgba(17,22,35,.90);
  color:#fff;font-size:34px;line-height:1.22;font-weight:800;text-align:center;padding:14px 30px;border-radius:18px;
  box-shadow:0 18px 50px rgba(0,0,0,.28)}
'''

JS = r'''
const TL = __TIMELINE__;
const tl = gsap.timeline({paused:true});
window.__timelines = window.__timelines || {};
window.__timelines["main"] = tl;
tl.fromTo('#prog',{scaleX:0},{scaleX:1,duration:TL.duracion,ease:'none'},0);

/* portada */
tl.fromTo('.intro-top',{opacity:0,y:-18},{opacity:1,y:0,duration:.6,ease:'power2.out'},.3);
tl.fromTo('.intro-left .reveal-auto',{opacity:0,y:30},{opacity:1,y:0,duration:.7,stagger:.16,ease:'power3.out'},.7);
tl.fromTo('.intro-right',{opacity:0,x:40},{opacity:1,x:0,duration:.8,ease:'power3.out'},1.3);
tl.fromTo('.role',{opacity:0,y:24,scale:.96},{opacity:1,y:0,scale:1,duration:.5,stagger:.08,ease:'back.out(1.4)'},1.7);
tl.fromTo('.intro-foot',{opacity:0},{opacity:1,duration:.6},2.4);
tl.fromTo('.start-wrap',{opacity:0,scale:.8},{opacity:1,scale:1,duration:.6,ease:'back.out(1.8)'},2.8);
tl.to('.start-btn',{scale:1.06,duration:.7,yoyo:true,repeat:12,ease:'sine.inOut'},3.5);
tl.fromTo('.cursor',{opacity:0,x:70,y:90},{opacity:1,x:0,y:0,duration:1.1,ease:'power2.inOut'},TL.intro-7.2);
tl.to('.cursor',{scale:.78,duration:.18,yoyo:true,repeat:1,ease:'power2.in'},TL.intro-6.1);
tl.fromTo('.ripple',{opacity:.9,scale:.2},{opacity:0,scale:2.4,duration:.8,ease:'power2.out'},TL.intro-6.1);
tl.to('.intro-fade',{opacity:1,duration:.9,ease:'power2.in'},TL.intro-1.3);

/* escenas */
document.querySelectorAll('.scene').forEach(scEl => {
  const id = scEl.id.replace('sc-','');
  const sc = TL.escenas.find(x => x.id === id);
  if (!sc) {
    if (id === 'outro') {
      tl.fromTo(scEl.querySelectorAll('.reveal-auto'),{opacity:0,y:28},{opacity:1,y:0,duration:.7,stagger:.12,ease:'power3.out'},parseFloat(scEl.dataset.start)+.2);
    }
    const bg = scEl.querySelector('.bg');
    if (bg) tl.fromTo(bg,{scale:1.06},{scale:1,duration:Math.max(1,parseFloat(scEl.dataset.duration)||4),ease:'none'},parseFloat(scEl.dataset.start)||0);
    return;
  }
  tl.fromTo(scEl.querySelector('.scene-inner'),{opacity:0,y:24},{opacity:1,y:0,duration:.65,ease:'power3.out'},Math.max(0,sc.start-.2));
  tl.fromTo(scEl.querySelectorAll('.reveal'),{opacity:0,y:26,scale:.98},{opacity:1,y:0,scale:1,duration:.5,stagger:.08,ease:'back.out(1.4)'},Math.max(0,sc.start-.05));
  const bg = scEl.querySelector('.bg');
  if (bg) tl.fromTo(bg,{scale:1.06},{scale:1,duration:Math.max(1,sc.end-sc.start),ease:'none'},sc.start);

  const breath = scEl.querySelector('.breath');
  if (breath) tl.to(breath,{scale:1.12,duration:2.4,yoyo:true,repeat:Math.ceil((sc.end-sc.start)/4.8),ease:'sine.inOut'},sc.start+1);

  let prev = sc.lineas[0].quien;
  sc.lineas.forEach((l,i)=>{
    if (i>0 && l.quien !== prev) {
      tl.to(scEl.querySelector('#sp-'+prev),{opacity:0,y:12,duration:.26,ease:'power2.in'},l.start-.3);
      tl.fromTo(scEl.querySelector('#sp-'+l.quien),{opacity:0,y:16},{opacity:1,y:0,duration:.4,ease:'power3.out',immediateRender:false},l.start-.12);
    }
    prev = l.quien;
    scEl.querySelectorAll('[data-at="'+l.id+'"]').forEach(el=>{
      tl.fromTo(el,{opacity:0,y:18},{opacity:1,y:0,duration:.5,ease:'power2.out'},l.start+.05);
    });
  });
});

tl.seek(0);
'''


def build_html():
    intro, outro = build_intro(), build_outro()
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
<div id="root" data-composition-id="main" data-start="0" data-duration="{TL["duracion"]:.3f}"
     data-width="1920" data-height="1080" data-fps="24">
{intro}
{"".join(scene_html(sc, i) for i, sc in enumerate(TL["escenas"], 1))}
{outro}
<div class="brand">{ico("shield", 26)} FUNDAUPN · FORO</div>
<div id="caps">{build_captions()}</div>
<div id="prog-wrap"><div id="prog"></div></div>
{build_audio()}
</div>
<script>{js}</script>
</body>
</html>
'''


if __name__ == "__main__":
    html_text = build_html()
    (VIDEO / "index.html").write_text(html_text, encoding="utf-8")
    print("index.html generado:", len(html_text), "bytes")
