# -*- coding: utf-8 -*-
"""Reconstruye los subtitulos con tiempos reales de palabra.

edge-tts 7.x usa SentenceBoundary por defecto, por eso los .words.json
quedaron vacios. Aqui se vuelve a sintetizar cada linea con
boundary="WordBoundary" al ritmo base del personaje y luego se escala el
tiempo al audio final ya generado (que se sintetizo a otro ritmo).
"""
import asyncio, json, pathlib, shutil

import edge_tts
from mutagen.mp3 import MP3

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIO = ROOT / "video" / "audio"
TL_PATH = ROOT / "video" / "timeline.json"
GUION = json.loads((ROOT / "guion" / "guion.json").read_text(encoding="utf-8"))
TL = json.loads(TL_PATH.read_text(encoding="utf-8"))

VOICE_TODOS = "es-MX-DaliaNeural"
TMP = AUDIO / "_align"
TMP.mkdir(exist_ok=True)
SEM = asyncio.Semaphore(3)


def base_rate(who):
    if who == "todos":
        return "+6%"
    return GUION["personajes"][who]["rate"]


async def synth_words(text, voice, rate, out_mp3):
    comm = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary", max_retries=4)
    raw = []
    with open(out_mp3, "wb") as f:
        async for ch in comm.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                raw.append([ch["offset"] / 1e7, ch["duration"] / 1e7, ch["text"]])
    return raw


async def one(line):
    lid = line["id"]
    who = line["quien"]
    voice = VOICE_TODOS if who == "todos" else GUION["personajes"][who]["voz"]
    tmp = TMP / f"{lid}.mp3"
    async with SEM:
        for attempt in range(3):
            try:
                raw = await synth_words(line["texto"], voice, base_rate(who), tmp)
                break
            except Exception as exc:  # red inestable
                print(f"  reintento {lid} ({attempt + 1}/3): {exc}", flush=True)
                await asyncio.sleep(2 + attempt * 3)
        else:
            raise RuntimeError(f"No se pudo alinear {lid}")
    base_dur = MP3(tmp).info.length
    scale = line["duration"] / base_dur
    words = [[round(o * scale, 3), round(d * scale, 3), t] for o, d, t in raw]
    tmp.unlink(missing_ok=True)
    print(f"  {lid}: {len(words)} palabras, x{scale:.3f}", flush=True)
    return words


def make_captions(words, start):
    cues, cur = [], []
    for w in words:
        cur.append(w)
        dur = (w[0] + w[1]) - cur[0][0]
        if len(cur) >= 9 or dur >= 4.2:
            cues.append(cur)
            cur = []
    if cur:
        cues.append(cur)
    out = []
    for c in cues:
        t0 = start + c[0][0]
        t1 = start + max(x[0] + x[1] for x in c) + 0.12
        out.append({"start": round(t0, 3), "end": round(t1, 3), "text": " ".join(x[2] for x in c)})
    return out


async def main():
    lines = [l for sc in TL["escenas"] for l in sc["lineas"]]
    print(f"Alineando {len(lines)} lineas...", flush=True)
    results = await asyncio.gather(*(one(l) for l in lines))
    words_by_id = {l["id"]: w for l, w in zip(lines, results)}

    srt = []
    n = 0
    for sc in TL["escenas"]:
        for line in sc["lineas"]:
            words = words_by_id[line["id"]]
            (AUDIO / f"{line['id']}.words.json").write_text(
                json.dumps(words, ensure_ascii=False), encoding="utf-8")
            line["captions"] = make_captions(words, line["start"])
            for c in line["captions"]:
                n += 1

                def ts(t):
                    h = int(t // 3600)
                    m = int(t % 3600 // 60)
                    s = int(t % 60)
                    ms = int(round((t - int(t)) * 1000))
                    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

                srt.append(f"{n}\n{ts(c['start'])} --> {ts(c['end'])}\n{c['text']}\n")

    TL_PATH.write_text(json.dumps(TL, ensure_ascii=False, indent=1), encoding="utf-8")
    (ROOT / "video" / "captions.srt").write_text("\n".join(srt), encoding="utf-8")
    try:
        shutil.rmtree(TMP)
    except OSError:
        pass
    caps = sum(len(l["captions"]) for sc in TL["escenas"] for l in sc["lineas"])
    print(f"Listo: {caps} subtitulos en {TL_PATH}")


if __name__ == "__main__":
    asyncio.run(main())
