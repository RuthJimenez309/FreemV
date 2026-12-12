# Los tipos de contenidos de aprendizaje

Foro académico de **12 minutos** en estilo caricatura, producido con
[HyperFrames](https://github.com/heygen-com/hyperframes) para el **Diplomado de
Docencia Universitaria – FUNDAUPN**. Una llamada fraudulenta abre la conversación
y, a partir de ella, seis participantes explican los contenidos conceptuales,
procedimentales, actitudinales y socioafectivos, y su aplicación en
ciberseguridad.

- **Duración:** 12:00.4 (720.4 s)
- **Formato:** 1920 × 1080, 24 fps, H.264 + AAC
- **Idioma:** español
- **Voces:** edge-tts (neural), una voz distinta por personaje
- **Escenas:** portada informativa + 7 escenas + cierre
- **Subtítulos:** 150 rótulos sincronizados palabra por palabra (`video/captions.srt`)

## Datos del foro

| Dato | Detalle |
|---|---|
| Diplomado | Diplomado de Docencia Universitaria – FUNDAUPN |
| Módulo | Planificación Pedagógica y Estrategias Didácticas en Educación Superior |
| Unidad | Unidad 2: Los tipos de contenidos de aprendizaje |
| Docente | Dr. Gustavo González |
| Fecha | 13/21/26 |
| Duración | 12 minutos |

## Personajes y voces

| Personaje | Rol | Voz |
|---|---|---|
| Victoria Alfaro | Moderadora | `es-MX-DaliaNeural` |
| Alfredo Herrera | Contenidos conceptuales | `es-MX-JorgeNeural` |
| Enma Escobar | Contenidos procedimentales | `es-CO-SalomeNeural` |
| Yesy Herrera | Contenidos actitudinales | `es-AR-ElenaNeural` |
| María Guzmán | Contenidos socioafectivos | `es-CL-CatalinaNeural` |
| Ruth Jiménez | Docente invitada · Aplicación en Ciberseguridad | `es-ES-ElviraNeural` |
| Voz en off | Llamada fraudulenta | `es-ES-AlvaroNeural` |
| Los cuatro expositores | Intervención a la vez | `es-MX-DaliaNeural` |

Las caricaturas se generaron a partir de las fotos de los participantes con un
filtro de dibujo local (OpenCV). Las fotos originales se mantienen solo en local,
en `personajes/fotos/`, y no se publican por privacidad; las caricaturas están en
[`personajes/caricaturas/`](personajes/caricaturas/). Hay una ficha por personaje
en [`personajes/README.md`](personajes/README.md).

## Contenido

1. **Apertura: ¿Tiene cinco minutos?** — una llamada urgente plantea el caso.
2. **Ronda 1 · Saber qué** — contenidos conceptuales: hechos, conceptos y principios.
3. **Ronda 2 · Saber hacer** — contenidos procedimentales: colgar, verificar y reportar.
4. **Ronda 3 · Saber ser** — contenidos actitudinales: valores, actitudes y normas.
5. **Ronda 4 · Sentir y convivir** — contenidos socioafectivos: reconocer y regular el miedo.
6. **Preguntas del público** — una sola actividad, cuatro miradas y una rúbrica integral.
7. **Cierre: la llamada vuelve** — saber, hacer, valorar y respirar.

## Estructura del proyecto

```
guion/                 Guion completo, personajes y voces
personajes/            Fotos, caricaturas y fichas de los participantes
scripts/
  make_guion.py        Escribe el guion adaptado y los roles
  make_caricaturas.py  Convierte las fotos en retratos estilo caricatura
  build_audio.py       Genera las voces, los subtítulos y la línea de tiempo
  make_backgrounds.py  Genera los fondos SVG
  mix_audio.py         Mezcla voces + música en un solo MP3
  build_video.py       Genera video/index.html (composición HyperFrames)
video/
  index.html           Composición principal
  timeline.json        Tiempos reales de escenas, líneas y subtítulos
  captions.srt         Subtítulos exportados
  tipos-de-contenidos.mp4  Video final (1080p, listo para descargar)
  assets/              Fondos y caricaturas incrustadas en el HTML
  audio/               Voces y mezcla final
```

## Cómo regenerar el video

Requisitos: Python 3.12+, Node.js 20+, FFmpeg y conexión a Internet para las voces.

```bash
python scripts/make_guion.py       # guion y roles
python scripts/make_caricaturas.py # caricaturas desde personajes/fotos/
python scripts/build_audio.py      # sintetiza las 41 líneas y los subtítulos
python scripts/make_backgrounds.py
python scripts/mix_audio.py
python scripts/build_video.py

cd video
npx --yes hyperframes@0.10.33 check
npx --yes hyperframes@0.10.33 render . -o renders/tipos-de-contenidos_1080p.mp4 -f 24 -q looks
```

> En equipos con poca RAM (8 GB o menos) el render completo puede agotar el
> tiempo de captura del navegador. En ese caso conviene renderizar por tramos y
> unirlos sin recodificar:
>
> ```bash
> npx --yes hyperframes@0.10.33 render . -o renders/part1.mp4 --start 0   --end 240   -f 24 -q looks --protocol-timeout 600000
> npx --yes hyperframes@0.10.33 render . -o renders/part2.mp4 --start 240 --end 480   -f 24 -q looks --protocol-timeout 600000
> npx --yes hyperframes@0.10.33 render . -o renders/part3.mp4 --start 480 --end 720.5 -f 24 -q looks --protocol-timeout 600000
>
> printf "file 'part1.mp4'\nfile 'part2.mp4'\nfile 'part3.mp4'\n" > renders/concat.txt
> ffmpeg -f concat -safe 0 -i renders/concat.txt -c copy -movflags +faststart renders/tipos-de-contenidos_1080p.mp4
> ```
 
> Las voces se generan con la API de `edge-tts`. Los fondos son SVG creados por
> los scripts y las caricaturas derivan de las fotos de los participantes; el
> proyecto no depende de bancos de imágenes ni de modelos generativos.

## Ver el video

**[Descargar el video (MP4, 1080p)](video/tipos-de-contenidos.mp4)** — también
puedes verlo directamente en el repositorio:
[`video/tipos-de-contenidos.mp4`](video/tipos-de-contenidos.mp4).

El archivo final ocupa unos 58 MB y dura 12:00.4. La copia maestra a máxima
calidad (CRF 16) se conserva fuera del repositorio en
`video/renders/tipos-de-contenidos_1080p.mp4`.

## Créditos

Proyecto realizado por **Ruth Jiménez** con la participación de
**Victoria Alfaro, Alfredo Herrera, Enma Escobar, Yesy Herrera y María Guzmán**.
Docente del módulo: **Dr. Gustavo González** · FUNDAUPN.
Inspirado en el flujo de trabajo de
[HyperFrames](https://github.com/heygen-com/hyperframes).

> Material educativo. Las situaciones y los diálogos son ilustrativos y buscan
> relacionar los cuatro tipos de contenidos con la formación en ciberseguridad.
