# -*- coding: utf-8 -*-
"""Mezcla las 41 voces y la musica de fondo en un solo MP3.

Un unico audio en la composicion evita decenas de pistas y hace el render
mas rapido y fiable.
"""
import json, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
VIDEO = ROOT / "video"
AUDIO = VIDEO / "audio"
TL = json.loads((VIDEO / "timeline.json").read_text(encoding="utf-8"))
FFMPEG = r"C:\Users\Ruth\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe"

lines = [l for sc in TL["escenas"] for l in sc["lineas"]]
cmd = [FFMPEG, "-y"]
for line in lines:
    cmd += ["-i", str(VIDEO / line["audio"])]
cmd += ["-stream_loop", "-1", "-i", str(AUDIO / "bed.mp3")]

parts = []
for i, line in enumerate(lines):
    ms = int(round(line["start"] * 1000))
    parts.append(
        f"[{i}:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,"
        f"adelay={ms}:all=1[a{i}]"
    )
bed_i = len(lines)
parts.append(
    f"[{bed_i}:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,volume=0.10[ab]"
)
mix = "".join(f"[a{i}]" for i in range(len(lines))) + "[ab]"
parts.append(
    mix + f"amix=inputs={len(lines) + 1}:duration=longest:normalize=0,"
    "alimiter=limit=0.95,aresample=48000[out]"
)

cmd += ["-filter_complex", ";".join(parts), "-map", "[out]",
        "-t", f"{TL['duracion']:.3f}", "-c:a", "libmp3lame", "-b:a", "192k",
        str(AUDIO / "mix.mp3")]

print("Mezclando", len(lines), "voces + cama musical...", flush=True)
p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
if p.returncode != 0:
    print(p.stderr[-3000:])
    raise SystemExit(p.returncode)
print("mix.mp3 listo:", (AUDIO / "mix.mp3").stat().st_size, "bytes")
