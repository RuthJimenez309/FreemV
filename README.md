# Ciberseguridad: protege tu mundo digital

Video educativo de **11 minutos** en estilo caricatura, producido con
[HyperFrames](https://github.com/heygen-com/hyperframes). Cuatro especialistas
visitan un aula para conversar con dos estudiantes sobre los ataques más
comunes y los hábitos que nos protegen en línea.

- **Duración:** 10:58.6 (≈ 11 minutos)
- **Formato:** 1920 × 1080, 24 fps, H.264 + AAC
- **Idioma:** español
- **Voces:** edge-tts (neural), una voz distinta por personaje
- **Escenas:** introducción + 10 escenas + cierre
- **Subtítulos:** 185 rótulos sincronizados palabra por palabra (`video/captions.srt`)

## Personajes y voces

| Personaje | Rol | Voz |
|---|---|---|
| Victoria Alfaro | Estudiante, presenta la clase | `es-MX-DaliaNeural` |
| Yesy Herrera | Estudiante, modera y pregunta | `es-AR-ElenaNeural` |
| Ruth Jiménez | Experta en seguridad de la información | `es-ES-ElviraNeural` |
| Enma Escobar | Experta en análisis de amenazas | `es-CO-SalomeNeural` |
| José Herrera | Ingeniero en ciberseguridad ofensiva | `es-MX-JorgeNeural` |
| María Yanez | Especialista en privacidad y datos | `es-ES-XimenaNeural` |

Los retratos vectoriales están en [`personajes/`](personajes/), con una ficha
por personaje en [`personajes/README.md`](personajes/README.md).

## Contenido

1. **Bienvenida** — la ciberseguridad nos toca a todos.
2. **Hoy nos acompañan** — presentación del aula y de las cuatro personas expertas.
3. **¿Qué protege la ciberseguridad?** — disponibilidad, confidencialidad e integridad.
4. **Phishing** — cómo reconocer un correo que intenta engañarnos.
5. **Ransomware** — archivos secuestrados y la importancia del respaldo.
6. **Contraseñas que sí resisten** — contraseñas largas, únicas y verificación en dos pasos.
7. **El tamaño del problema** — cifras y ataques más reportados.
8. **Cinco hábitos que te protegen** — lista práctica para el día a día.
9. **Preguntas del aula** — contraseñas reutilizadas y redes wifi públicas.
10. **Cierre** — gracias y llamado a compartir.

## Estructura del proyecto

```
guion/                 Guion completo, personajes y voces
personajes/            Retratos SVG + fichas
scripts/
  make_characters.py   Genera los retratos
  build_audio.py       Genera las voces y la línea de tiempo
  make_words.py        Alinea subtítulos con WordBoundary
  make_backgrounds.py  Genera los fondos SVG
  mix_audio.py         Mezcla voces + música en un solo MP3
  build_video.py       Genera video/index.html (composición HyperFrames)
video/
  index.html           Composición principal
  timeline.json        Tiempos reales de escenas, líneas y subtítulos
  captions.srt         Subtítulos exportados
  assets/              Fondos y retratos incrustados en el HTML
  audio/               Voces, palabras y mezcla final
```

## Cómo regenerar el video

Requisitos: Python 3.12+, Node.js 20+, FFmpeg y conexión a Internet para las voces.

```bash
python scripts/make_characters.py
python scripts/build_audio.py     # sintetiza las 35 líneas
python scripts/make_words.py      # subtítulos con tiempos reales
python scripts/make_backgrounds.py
python scripts/mix_audio.py
python scripts/build_video.py

cd video
npx --yes hyperframes@latest check
npx --yes hyperframes@latest render . -o renders/ciberseguridad_1080p.mp4 -f 24 -q looks
```

> Las voces se generan con la API de `edge-tts`. Los retratos y fondos son SVG
> creados por los scripts, de modo que el proyecto no depende de bancos de
> imágenes ni de modelos generativos.

## Ver el video

El MP4 final se publica como *release* del repositorio:
**[Descargar el video](https://github.com/RuthJimenez309/FreemV/releases/latest)**

## Créditos

Proyecto realizado por **Ruth Jiménez** con la participación de
**Victoria Alfaro, Yesy Herrera, Enma Escobar, José Herrera y María Yanez**.
Inspirado en el flujo de trabajo de
[HyperFrames](https://github.com/heygen-com/hyperframes).

> Material educativo. Las cifras de la escena 7 son ilustrativas y sirven para
> comparar la frecuencia relativa de distintos tipos de incidentes.
