# -*- coding: utf-8 -*-
"""Genera las voces de los personajes con edge-tts y arma la linea de tiempo.
Ajusta el ritmo automaticamente para que el video dure ~12 minutos."""
import asyncio, json, pathlib
import edge_tts
from mutagen.mp3 import MP3

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIO = ROOT / "video" / "audio"
AUDIO.mkdir(parents=True, exist_ok=True)
GUION = json.loads((ROOT / "guion" / "guion.json").read_text(encoding="utf-8"))

VOICE_TODOS = "es-MX-DaliaNeural"
TARGET = 720.0
INTRO = 16.0
SCENE_GAP = 4.5
LINE_GAP = 0.9
OUTRO = 10.0


def pct(r):
    return f"{r:+.0f}%"


async def synth(text, voice, rate, mp3_path):
    comm = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
    words = []
    with open(mp3_path, "wb") as f:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                words.append([chunk["offset"] / 1e7, chunk["duration"] / 1e7, chunk["text"]])
    return words


def make_captions(words, start):
    cues, cur = [], []
    for w in words:
        cur.append(w)
        dur = (w[0] + w[1]) - cur[0][0]
        if len(cur) >= 9 or dur >= 4.2:
            cues.append(cur); cur = []
    if cur:
        cues.append(cur)
    out = []
    for c in cues:
        t0 = start + c[0][0]
        t1 = start + max(x[0] + x[1] for x in c) + 0.12
        out.append({"start": round(t0, 3), "end": round(t1, 3), "text": " ".join(x[2] for x in c)})
    return out


def all_lines():
    for scene in GUION["escenas"]:
        for line in scene["lineas"]:
            yield scene, line


def base_rate(who):
    if who == "todos":
        return 6
    return int(GUION["personajes"][who]["rate"].replace("%", "").replace("+", ""))


def non_speech():
    n = len(GUION["escenas"])
    lines = sum(len(s["lineas"]) for s in GUION["escenas"])
    return INTRO + OUTRO + n * SCENE_GAP + (lines - n) * LINE_GAP


async def generate_all(rates):
    durations = {}
    for scene, line in all_lines():
        who = line["quien"]
        voice = VOICE_TODOS if who == "todos" else GUION["personajes"][who]["voz"]
        mp3 = AUDIO / f"{line['id']}.mp3"
        words = await synth(line["texto"], voice, pct(rates[line["id"]]), mp3)
        (AUDIO / f"{line['id']}.words.json").write_text(json.dumps(words), encoding="utf-8")
        durations[line["id"]] = MP3(mp3).info.length
    return durations


async def main():
    needed = TARGET - non_speech()
    r0 = {line["id"]: base_rate(line["quien"]) for _, line in all_lines()}
    print(f"Objetivo de voz: {needed:.1f}s (total {TARGET:.0f}s)", flush=True)

    print("Pasada 1", flush=True)
    d0 = await generate_all(r0)
    s0 = sum(d0.values())
    print(f"  voz={s0:.1f}s  total={s0 + non_speech():.1f}s", flush=True)

    rates = r0
    dur_total = s0
    if abs(s0 - needed) > 2:
        delta = max(min((s0 - needed) / s0 * 100, 6), -6)  # pp: + acelera
        rates = {k: min(max(v + delta, -35), 20) for k, v in r0.items()}
        print(f"Pasada 2 (delta {delta:+.2f} pp)", flush=True)
        d1 = await generate_all(rates)
        s1 = sum(d1.values())
        dur_total = s1
        print(f"  voz={s1:.1f}s  total={s1 + non_speech():.1f}s", flush=True)
        if abs(s1 - needed) > 1.5:
            slope = (s1 - s0) / delta if abs(delta) > 1e-6 else -6
            step = max(min((needed - s1) / slope, 6), -6)
            rates = {k: min(max(v + step, -35), 20) for k, v in rates.items()}
            print(f"Pasada 3 (paso {step:+.2f} pp)", flush=True)
            d2 = await generate_all(rates)
            dur_total = sum(d2.values())
            print(f"  voz={dur_total:.1f}s  total={dur_total + non_speech():.1f}s", flush=True)

    # reconstruye duraciones reales de los archivos finales
    durs = {line["id"]: MP3(AUDIO / f"{line['id']}.mp3").info.length for _, line in all_lines()}

    timeline = {"duracion": 0, "intro": INTRO, "escenas": [], "personajes": GUION["personajes"]}
    t = INTRO
    for scene in GUION["escenas"]:
        s_start = t
        s_lines = []
        for line in scene["lineas"]:
            dur = durs[line["id"]]
            words = json.loads((AUDIO / f"{line['id']}.words.json").read_text(encoding="utf-8"))
            s_lines.append({
                "id": line["id"], "quien": line["quien"], "texto": line["texto"],
                "audio": f"audio/{line['id']}.mp3",
                "start": round(t, 3), "duration": round(dur, 3),
                "captions": make_captions(words, t),
            })
            t += dur + LINE_GAP
        t += SCENE_GAP - LINE_GAP
        timeline["escenas"].append({
            "id": scene["id"], "titulo": scene["titulo"], "fondo": scene["fondo"],
            "puntos": scene["puntos"], "start": round(s_start, 3), "end": round(t, 3),
            "lineas": s_lines,
        })
        print(f"  {scene['id']} {scene['titulo']}: {s_start:.1f}s -> {t:.1f}s", flush=True)

    t += OUTRO
    timeline["duracion"] = round(t, 3)
    (ROOT / "video" / "timeline.json").write_text(json.dumps(timeline, ensure_ascii=False, indent=1), encoding="utf-8")

    # exporta SRT con los mismos tiempos de los subtitulos
    def ts(sec):
        h = int(sec // 3600); m = int(sec % 3600 // 60); s = int(sec % 60)
        ms = int(round((sec - int(sec)) * 1000))
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

    flat = [c for sc in timeline["escenas"] for line in sc["lineas"] for c in line["captions"]]
    srt, n = [], 0
    for i, c in enumerate(flat):
        end = c["end"]
        if i + 1 < len(flat):
            end = min(end, flat[i + 1]["start"] - 0.02)
        end = max(c["start"] + 0.10, end)
        n += 1
        srt.append(f"{n}\n{ts(c['start'])} --> {ts(end)}\n{c['text']}\n")
    (ROOT / "video" / "captions.srt").write_text("\n".join(srt), encoding="utf-8")
    print(f"TOTAL: {t:.1f}s ({t/60:.2f} min) · {n} subtitulos")


if __name__ == "__main__":
    asyncio.run(main())
