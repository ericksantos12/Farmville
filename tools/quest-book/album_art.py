# -*- coding: utf-8 -*-
"""Decoração do capítulo Álbum do Vale (MF05): título, etiquetas, câmera, varal de fotos e negativo.

Rode da raiz: python tools/quest-book/album_art.py   (depois: gen.py --only MF05)
Gera PNGs em kubejs/assets/lilyvale/textures/quests/album/. Tudo é pixel art 2D desenhada aqui em
resolução nativa e ampliada sem suavização; o texto usa a fonte bitmap do Minecraft (tide_art.McFont).
A câmera grande é o ícone da própria câmera do Exposure, ampliado.
"""
import glob
import io
import math
import os
import sys
import zipfile

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(__file__))
from tide_art import McFont, gradient_text  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'kubejs', 'assets', 'lilyvale', 'textures', 'quests', 'album')

TINTA = (0x2A, 0x1A, 0x12)          # contorno marrom-escuro
CREME = (0xFA, 0xF0, 0xD8)
AMBAR = (0xE0, 0x9A, 0x48)
FILME = (0x22, 0x1C, 0x1A)
PAPEL = (0xF6, 0xF4, 0xEE)

# (arquivo, texto, ícone)
ETIQUETAS = [
    ('etiqueta_camera', 'Câmera e filme', 'rolo'),
    ('etiqueta_laboratorio', 'Laboratório', 'lampada'),
    ('etiqueta_album', 'Álbum e desafios', 'foto'),
]


def up(img, k):
    return img.resize((img.width * k, img.height * k), Image.NEAREST)


def contorno(img, cor=TINTA, raio=3):
    base = Image.new('RGBA', img.size, cor + (0,))
    base.putalpha(img.getchannel('A').filter(ImageFilter.MaxFilter(raio)))
    return Image.alpha_composite(base, img)


# ---------------------------------------------------------------- cenas em miniatura
def cena(tipo, w, h):
    """Paisagens do vale em poucos pixels: campo, casa à noite, mar e cerejeira."""
    img = Image.new('RGBA', (w, h), (0, 0, 0, 255))
    d = ImageDraw.Draw(img)
    noite = tipo == 'casa'
    for y in range(h):
        k = y / max(1, h - 1)
        if noite:
            cor = (int(0x1C + 0x20 * k), int(0x24 + 0x28 * k), int(0x4C + 0x30 * k))
        else:
            cor = (int(0x7C + 0x50 * k), int(0xB8 + 0x30 * k), int(0xEC + 0x10 * k))
        d.line((0, y, w, y), fill=cor + (255,))
    chao = h * 2 // 3
    if tipo == 'campo':
        d.ellipse((w - 7, 1, w - 3, 5), fill=(0xFF, 0xE0, 0x6A, 255))
        for x in range(w):
            y0 = chao - round(1.5 * math.sin(x / 3.0))
            d.line((x, y0, x, h), fill=(0x6C, 0xB0, 0x4C, 255))
        for x in range(1, w - 1, 2):
            d.line((x, h - 4, x, h - 2), fill=(0xE8, 0xC8, 0x4C, 255))
    elif tipo == 'casa':
        for sx, sy in ((2, 2), (6, 4), (w - 4, 3), (w // 2, 1)):
            d.point((sx, sy), fill=(0xFF, 0xFF, 0xE0, 255))
        d.ellipse((w - 8, 1, w - 5, 4), fill=(0xF4, 0xF0, 0xD0, 255))
        d.rectangle((0, chao + 1, w, h), fill=(0x2C, 0x4C, 0x2C, 255))
        cx = w // 2 - 4
        d.rectangle((cx, chao - 3, cx + 7, chao + 1), fill=(0x8A, 0x5C, 0x34, 255))
        d.polygon([(cx - 1, chao - 3), (cx + 3, chao - 7), (cx + 4, chao - 7), (cx + 8, chao - 3)], fill=(0xA8, 0x34, 0x2C, 255))
        d.rectangle((cx + 2, chao - 2, cx + 3, chao - 1), fill=(0xFF, 0xD8, 0x5C, 255))
        d.rectangle((cx + 5, chao - 1, cx + 6, chao + 1), fill=(0x4A, 0x30, 0x1C, 255))
    elif tipo == 'mar':
        d.rectangle((0, chao, w, h), fill=(0x2E, 0x7C, 0xC8, 255))
        for x in range(0, w, 3):
            d.point((x, chao + 2), fill=(0xC8, 0xEC, 0xFF, 255))
        bx = w // 2 - 3
        d.polygon([(bx, chao - 1), (bx + 7, chao - 1), (bx + 6, chao + 1), (bx + 1, chao + 1)], fill=(0x7A, 0x4E, 0x2A, 255))
        d.line((bx + 3, chao - 7, bx + 3, chao - 1), fill=(0x5A, 0x38, 0x1C, 255))
        d.polygon([(bx + 4, chao - 7), (bx + 4, chao - 2), (bx + 7, chao - 2)], fill=CREME + (255,))
    elif tipo == 'cerejeira':
        d.rectangle((0, chao + 1, w, h), fill=(0x7C, 0xC0, 0x5C, 255))
        tx = w // 2
        d.line((tx, chao - 2, tx, chao + 1), fill=(0x5A, 0x38, 0x24, 255))
        d.ellipse((tx - 4, chao - 7, tx + 4, chao - 1), fill=(0xF4, 0xA8, 0xC8, 255))
        d.point((tx - 2, chao - 5), fill=(0xFF, 0xD8, 0xE8, 255))
        d.point((tx + 2, chao - 4), fill=(0xD8, 0x7C, 0xA8, 255))
        for px in (2, w - 3):
            d.point((px, h - 2), fill=(0xF4, 0xA8, 0xC8, 255))
    return img


# ---------------------------------------------------------------- peças
def faixa_filme(w, k=3, quadros=('campo', 'casa', 'mar', 'cerejeira')):
    """Tira de filme horizontal (nativa): furos em cima e embaixo e quadros com cenas."""
    h = 16
    f = Image.new('RGBA', (w, h), FILME + (255,))
    d = ImageDraw.Draw(f)
    for x in range(1, w - 1, 4):
        d.rectangle((x, 1, x + 1, 2), fill=CREME + (255,))
        d.rectangle((x, h - 3, x + 1, h - 2), fill=CREME + (255,))
    n = len(quadros)
    qw = (w - 4 - 2 * (n - 1)) // n
    for i, t in enumerate(quadros):
        f.alpha_composite(cena(t, qw, 8), (2 + i * (qw + 2), 4))
    return up(f, k)


def titulo(font):
    text = gradient_text(font, 'Álbum do Vale', CREME, AMBAR, 7, outline=TINTA)
    sub = gradient_text(font, 'Cada clique, uma lembrança', (0xFF, 0xE8, 0xC8), (0xE8, 0xA8, 0x78), 3, outline=TINTA)
    faixa = faixa_filme((text.width + 24) // 3)
    W = max(faixa.width, text.width)
    img = Image.new('RGBA', (W, text.height + faixa.height + sub.height + 6), (0, 0, 0, 0))
    img.alpha_composite(text, ((W - text.width) // 2, 0))
    img.alpha_composite(faixa, ((W - faixa.width) // 2, text.height - 2))
    img.alpha_composite(sub, ((W - sub.width) // 2, text.height + faixa.height + 4))
    return img


def icone(tipo):
    """Ícones de 12 px para as etiquetas."""
    i = Image.new('RGBA', (12, 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(i)
    if tipo == 'rolo':          # rolo de filme com a ponta puxada
        d.rectangle((1, 2, 6, 10), fill=(0x3A, 0x34, 0x30, 255))
        d.rectangle((1, 2, 6, 3), fill=(0xC8, 0xC0, 0xB0, 255))
        d.rectangle((1, 9, 6, 10), fill=(0xC8, 0xC0, 0xB0, 255))
        d.rectangle((2, 4, 5, 8), fill=(0xE8, 0xB0, 0x30, 255))
        d.rectangle((7, 4, 11, 8), fill=FILME + (255,))
        for x in (8, 10):
            d.point((x, 4), fill=CREME + (255,))
            d.point((x, 8), fill=CREME + (255,))
    elif tipo == 'lampada':     # lâmpada vermelha de câmara escura
        d.ellipse((2, 1, 9, 8), fill=(0xE0, 0x34, 0x2C, 255))
        d.ellipse((3, 2, 5, 4), fill=(0xFF, 0x9C, 0x88, 255))
        d.rectangle((4, 8, 7, 10), fill=(0x9A, 0x94, 0x8C, 255))
        d.line((4, 9, 7, 9), fill=(0x5A, 0x54, 0x4C, 255))
        d.point((1, 0), fill=(0xFF, 0x7C, 0x6C, 160))
        d.point((10, 0), fill=(0xFF, 0x7C, 0x6C, 160))
    else:                       # fotografia com moldura branca
        d.rectangle((1, 1, 10, 11), fill=PAPEL + (255,))
        i.alpha_composite(cena('campo', 8, 7), (2, 2))
    return contorno(i, raio=3)


def etiqueta(font, texto, tipo):
    t = gradient_text(font, texto, CREME, (0xE8, 0xC8, 0x9C), 4, outline=TINTA)
    ic = up(icone(tipo), 4)
    img = Image.new('RGBA', (ic.width + 8 + t.width, max(ic.height, t.height)), (0, 0, 0, 0))
    img.alpha_composite(ic, (0, (img.height - ic.height) // 2))
    img.alpha_composite(t, (ic.width + 8, (img.height - t.height) // 2 + 2))
    return img


def camera():
    """O ícone da câmera do Exposure, ampliado, com contorno e um brilho de flash."""
    z = zipfile.ZipFile(glob.glob(os.path.join(ROOT, 'mods', 'exposure-forge*.jar'))[0])
    cam = Image.open(io.BytesIO(z.read('assets/exposure/textures/item/camera/camera_gui.png'))).convert('RGBA')
    img = Image.new('RGBA', (24, 22), (0, 0, 0, 0))
    img.alpha_composite(cam, (2, 5))
    d = ImageDraw.Draw(img)
    for x, y in ((19, 2), (19, 3), (19, 1), (18, 2), (20, 2), (21, 5), (17, 0)):
        d.point((x, y), fill=(0xFF, 0xF4, 0xB0, 255))
    d.point((22, 0), fill=(0xFF, 0xF4, 0xB0, 180))
    return up(contorno(img, raio=3), 10)


def polaroide(tipo, ang):
    p = Image.new('RGBA', (18, 21), PAPEL + (255,))
    ImageDraw.Draw(p).rectangle((0, 0, 17, 20), outline=(0xC8, 0xC4, 0xB8, 255))
    p.alpha_composite(cena(tipo, 14, 13), (2, 2))
    return p.rotate(ang, resample=Image.NEAREST, expand=True)


def varal():
    """Corda entre dois postes, com três polaroides presas por prendedores de madeira."""
    w, h = 84, 40
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for x in (1, w - 3):
        d.rectangle((x, 2, x + 1, h - 1), fill=(0x7A, 0x52, 0x2E, 255))
        d.point((x, 2), fill=(0xA8, 0x7C, 0x48, 255))

    def corda_y(x):
        return 4 + round(5 * math.sin(math.pi * (x - 2) / (w - 4)))
    for x in range(2, w - 2):
        d.point((x, corda_y(x)), fill=(0xD8, 0xC8, 0xA8, 255))
    for cx, tipo, ang in ((18, 'campo', 4), (42, 'mar', -3), (66, 'cerejeira', 5)):
        p = polaroide(tipo, ang)
        y = corda_y(cx)
        img.alpha_composite(p, (cx - p.width // 2, y))
        d.rectangle((cx - 1, y - 2, cx, y + 2), fill=(0xC8, 0x94, 0x58, 255))
        d.point((cx, y - 2), fill=(0xE8, 0xB8, 0x78, 255))
    return up(contorno(img, raio=3), 6)


def negativo():
    return contorno(faixa_filme(152, k=1, quadros=('casa', 'campo', 'cerejeira', 'mar', 'campo', 'casa')), raio=3).resize(
        (152 * 5, 16 * 5), Image.NEAREST)


def main():
    os.makedirs(OUT, exist_ok=True)
    font = McFont()
    titulo(font).save(os.path.join(OUT, 'titulo.png'))
    for arq, texto, tipo in ETIQUETAS:
        etiqueta(font, texto, tipo).save(os.path.join(OUT, arq + '.png'))
    camera().save(os.path.join(OUT, 'camera.png'))
    varal().save(os.path.join(OUT, 'varal.png'))
    negativo().save(os.path.join(OUT, 'negativo.png'))
    for f in sorted(os.listdir(OUT)):
        print('%-26s %s' % (f, Image.open(os.path.join(OUT, f)).size))


if __name__ == '__main__':
    main()
