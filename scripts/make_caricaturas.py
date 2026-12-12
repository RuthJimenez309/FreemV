# -*- coding: utf-8 -*-
"""Convierte las fotos de los participantes en retratos estilo caricatura.

No usa modelos generativos: recorta el rostro, encuadra un avatar cuadrado y
aplica un filtro de dibujo animado (color plano + contornos) con OpenCV.
"""
import pathlib, shutil, os
import cv2
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
FOTOS = ROOT / "personajes" / "fotos"
OUT = ROOT / "personajes" / "caricaturas"
OUT.mkdir(parents=True, exist_ok=True)

MODEL = ROOT / "scripts" / "face_detection_yunet_2023mar.onnx"
CREAM = (233, 243, 248)  # BGR de #f8f3e9

PERSONAS = ["victoria", "alfredo", "enma", "yesy", "maria", "ruth"]


def face_box(img):
    h, w = img.shape[:2]
    if MODEL.exists():
        det = cv2.FaceDetectorYN.create(str(MODEL), "", (320, 320), 0.6, 0.3, 5000)
        det.setInputSize((w, h))
        n, faces = det.detect(img)
        if faces is not None and len(faces):
            f = max(faces, key=lambda z: z[2] * z[3])
            return [int(v) for v in f[:4]]
    return [int(w * 0.28), int(h * 0.16), int(w * 0.44), int(h * 0.5)]


def square_portrait(img, box):
    h, w = img.shape[:2]
    x, y, fw, fh = box
    side = int(max(fw, fh) * 2.35)
    side = max(side, int(min(w, h) * 0.92))
    cx = x + fw // 2
    cy = y + fh // 2 + int(fh * 0.12)
    x0, y0 = cx - side // 2, cy - side // 2
    x1, y1 = x0 + side, y0 + side

    pad_l = max(0, -x0); pad_t = max(0, -y0)
    pad_r = max(0, x1 - w); pad_b = max(0, y1 - h)
    if any((pad_l, pad_t, pad_r, pad_b)):
        img = cv2.copyMakeBorder(img, pad_t, pad_b, pad_l, pad_r,
                                 cv2.BORDER_CONSTANT, value=CREAM)
        x0 += pad_l; y0 += pad_t; x1 += pad_l; y1 += pad_t
    crop = img[max(0, y0):y1, max(0, x0):x1]
    return cv2.resize(crop, (720, 720), interpolation=cv2.INTER_LANCZOS4)


def cartoonify(img):
    # suaviza la piel y aplana zonas de color
    flat = cv2.pyrMeanShiftFiltering(img, sp=9, sr=26, maxLevel=2)
    flat = cv2.bilateralFilter(flat, 9, 220, 220)

    # saturación y contraste de ilustración
    hsv = cv2.cvtColor(flat, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * 1.22, 0, 255)
    hsv[..., 2] = np.clip(hsv[..., 2] * 1.04, 0, 255)
    flat = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)

    # contornos limpios y algo gruesos
    gray = cv2.cvtColor(flat, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 38, 105)
    edges = cv2.dilate(edges, np.ones((2, 2), np.uint8), iterations=1)
    edges = cv2.GaussianBlur(edges, (3, 3), 0)
    ink = np.zeros_like(flat)
    ink[:] = (42, 38, 34)
    mask = (edges.astype(np.float32) / 255.0)[..., None] * 0.72
    out = flat.astype(np.float32) * (1 - mask) + ink.astype(np.float32) * mask
    return np.clip(out, 0, 255).astype(np.uint8)


def main():
    for key in PERSONAS:
        src = FOTOS / f"{key}.png"
        if not src.exists():
            print("Falta", src)
            continue
        img = cv2.imread(str(src))
        if img is None:
            print("No se pudo leer", src)
            continue
        box = face_box(img)
        portrait = square_portrait(img, box)
        toon = cartoonify(portrait)
        dst = OUT / f"{key}.png"
        cv2.imwrite(str(dst), toon, [cv2.IMWRITE_PNG_COMPRESSION, 6])
        print(f"{key}: {img.shape[1]}x{img.shape[0]} -> 720x720, "
              f"{dst.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
