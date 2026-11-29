# -*- coding: utf-8 -*-
"""Decoração de Engenhos e Ferrovias (EF01 Oficina de Engenhos, EF02 Logística em Movimento, EF03 Estações e Ferrovias).

Rode da raiz: python tools/quest-book/engenhos_art.py   (depois: gen.py --only EF01,EF02,EF03)
Gera PNGs em kubejs/assets/lilyvale/textures/quests/engenhos/. Tudo é pixel art 2D desenhada aqui em
resolução nativa e ampliada sem suavização; o texto usa a fonte bitmap do Minecraft (tide_art.McFont).
As posições ficam em engenhos.py.
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(__file__))
from tide_art import McFont, gradient_text  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'kubejs', 'assets', 'lilyvale', 'textures', 'quests', 'engenhos')

FERRO = (0x1E, 0x1C, 0x22)          # contorno
ANDESITA = [(0xC4, 0xC4, 0xBC), (0x9A, 0x9A, 0x92), (0x6E, 0x6E, 0x68)]
LATAO = [(0xF8, 0xD8, 0x78), (0xE0, 0xA8, 0x40), (0xA0, 0x70, 0x24)]
COBRE = [(0xF0, 0xA0, 0x70), (0xC8, 0x6C, 0x3C), (0x8C, 0x44, 0x24)]
MADEIRA = [(0xC8, 0x94, 0x58), (0xA0, 0x6C, 0x38), (0x6E, 0x48, 0x24)]
PAPELAO = [(0xE0, 0xB8, 0x80), (0xC0, 0x94, 0x5C), (0x8C, 0x64, 0x38)]
CREME = (0xFA, 0xF0, 0xD8)

# (arquivo, texto, ícone, paleta da placa)
PLACAS = [
    ('placa_andesita', 'Andesita', 'engrenagem', ANDESITA),
    ('placa_cinetica', 'Cinética', 'helice', ANDESITA),
    ('placa_latao', 'Latão', 'chama', LATAO),
    ('placa_cobre', 'Cobre e fluidos', 'gota', COBRE),
    ('placa_esteiras', 'Esteiras', 'esteira', ANDESITA),
    ('placa_pacotes', 'Pacotes', 'caixa', PAPELAO),
    ('placa_paineis', 'Painéis', 'painel', LATAO),
    ('placa_trilhos', 'Trilhos', 'trilho', ANDESITA),
    ('placa_rails', "Steam 'n' Rails", 'chama', COBRE),
    ('placa_acabamentos', 'Acabamentos', 'engrenagem', LATAO),
    ('placa_navegacao', 'Navegação', 'relogio', LATAO),
]
TITULOS = [
    ('titulo_oficina', 'Oficina de Engenhos', 'Da andesita ao latão', LATAO),
    ('titulo_logistica', 'Logística em Movimento', 'Esteiras, caixas e pedidos', PAPELAO),
    ('titulo_estacoes', 'Estações e Ferrovias', 'Trilhos que ligam o vale', COBRE),
]


def up(img, k):
    return img.resize((img.width * k, img.height * k), Image.NEAREST)


def contorno(img, cor=FERRO, raio=3):
    base = Image.new('RGBA', img.size, cor + (0,))
    base.putalpha(img.getchannel('A').filter(ImageFilter.MaxFilter(raio)))
    return Image.alpha_composite(base, img)


# ---------------------------------------------------------------- peças de máquina
def engrenagem(d, cx, cy, r, dentes, pal, eixo=True, fase=0.0):
    """Engrenagem com dentes quadrados, aro, raios e cubo."""
    claro, medio, escuro = pal
    for i in range(dentes):
        a = 2 * math.pi * i / dentes + fase
        for t in (-0.12, 0.0, 0.12):
            x = cx + (r + 1.5) * math.cos(a + t / max(1, r / 6))
            y = cy + (r + 1.5) * math.sin(a + t / max(1, r / 6))
            d.rectangle((round(x) - 1, round(y) - 1, round(x) + 1, round(y) + 1), fill=medio + (255,))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=medio + (255,))
    d.arc((cx - r, cy - r, cx + r, cy + r), 200, 340, fill=claro + (255,), width=1)
    d.arc((cx - r, cy - r, cx + r, cy + r), 20, 160, fill=escuro + (255,), width=1)
    ri = max(2, r - 3)
    d.ellipse((cx - ri, cy - ri, cx + ri, cy + ri), fill=escuro + (255,))
    for k in range(4):
        a = math.pi / 4 * (2 * k) + fase
        d.line((cx, cy, cx + ri * math.cos(a), cy + ri * math.sin(a)), fill=medio + (255,), width=2)
    if eixo:
        d.rectangle((cx - 1, cy - 1, cx + 1, cy + 1), fill=MADEIRA[2] + (255,))
        d.point((cx, cy), fill=MADEIRA[0] + (255,))


def icone(tipo, pal):
    i = Image.new('RGBA', (12, 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(i)
    if tipo == 'engrenagem':
        engrenagem(d, 6, 6, 3, 8, pal)
    elif tipo == 'helice':
        d.rectangle((5, 5, 6, 6), fill=MADEIRA[2] + (255,))
        for (x0, y0, x1, y1) in ((6, 0, 7, 5), (6, 6, 11, 7), (4, 6, 5, 11), (0, 4, 5, 5)):
            d.rectangle((x0, y0, x1, y1), fill=CREME + (255,))
    elif tipo == 'chama':
        d.polygon([(6, 0), (10, 6), (9, 10), (3, 10), (2, 6)], fill=(0xF0, 0x7C, 0x24, 255))
        d.polygon([(6, 3), (8, 7), (7, 10), (5, 10), (4, 7)], fill=(0xFF, 0xD8, 0x5C, 255))
    elif tipo == 'gota':
        d.polygon([(6, 0), (10, 6), (9, 10), (3, 10), (2, 6)], fill=(0x3C, 0x8C, 0xE0, 255))
        d.rectangle((4, 5, 5, 7), fill=(0xB8, 0xE0, 0xFF, 255))
    elif tipo == 'esteira':
        d.rounded_rectangle((0, 4, 11, 9), radius=2, fill=(0x3A, 0x34, 0x30, 255))
        for x in range(1, 11, 3):
            d.line((x, 5, x + 1, 5), fill=(0x6A, 0x62, 0x5A, 255))
        for x in (2, 9):
            d.ellipse((x - 1, 6, x + 1, 8), fill=ANDESITA[1] + (255,))
    elif tipo == 'caixa':
        d.rectangle((1, 2, 10, 10), fill=PAPELAO[1] + (255,))
        d.rectangle((1, 2, 10, 4), fill=PAPELAO[0] + (255,))
        d.line((5, 2, 6, 2), fill=PAPELAO[2] + (255,))
        d.rectangle((5, 2, 6, 10), fill=(0xD8, 0xC8, 0xA0, 255))
    elif tipo == 'painel':
        d.rectangle((0, 1, 11, 9), fill=(0x22, 0x2A, 0x2E, 255))
        for y, w in ((3, 8), (5, 6), (7, 9)):
            d.line((2, y, 2 + w - 1, y), fill=(0x7C, 0xE8, 0x9C, 255))
        d.rectangle((5, 10, 6, 11), fill=ANDESITA[2] + (255,))
    elif tipo == 'trilho':
        for x in (2, 9):
            d.line((x, 0, x, 11), fill=ANDESITA[0] + (255,))
        for y in range(1, 12, 3):
            d.line((0, y, 11, y), fill=MADEIRA[1] + (255,))
        for x in (2, 9):
            d.line((x, 0, x, 11), fill=ANDESITA[0] + (255,))
    elif tipo == 'relogio':
        d.ellipse((1, 1, 10, 10), fill=CREME + (255,), outline=LATAO[2] + (255,))
        d.line((5, 5, 5, 2), fill=FERRO + (255,))
        d.line((5, 5, 8, 6), fill=FERRO + (255,))
    return contorno(i, raio=3)


def placa(font, texto, tipo, pal):
    """Plaquinha de metal rebitada com ícone e texto."""
    t = gradient_text(font, texto, CREME, (0xE8, 0xD8, 0xB8), 3, outline=FERRO)
    ic = up(icone(tipo, pal), 3)
    w, h = (ic.width + 6 + t.width + 12) // 3 + 2, max(ic.height, t.height) // 3 + 4
    p = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(p)
    d.rectangle((0, 0, w - 1, h - 1), fill=pal[1] + (255,), outline=FERRO + (255,))
    d.line((1, 1, w - 2, 1), fill=pal[0] + (255,))
    d.line((1, h - 2, w - 2, h - 2), fill=pal[2] + (255,))
    for x, y in ((2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3)):
        d.point((x, y), fill=pal[2] + (255,))
    p = up(p, 3)
    p.alpha_composite(ic, (9, (p.height - ic.height) // 2))
    p.alpha_composite(t, (9 + ic.width + 6, (p.height - t.height) // 2 + 1))
    return p


def faixa_engrenagens(w, pal):
    """Fileira de engrenagens engrenadas, alternando tamanho, sobre um eixo."""
    h = 15
    f = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(f)
    d.rectangle((0, 7, w - 1, 8), fill=MADEIRA[2] + (255,))
    x, n = 6, 0
    while x < w - 5:
        r = 5 if n % 2 == 0 else 3
        engrenagem(d, x, 7, r, 10 if r == 5 else 7, pal if n % 2 == 0 else ANDESITA, fase=0.3 * n)
        x += r + (3 if n % 2 == 0 else 5) + 2
        n += 1
    return f


def titulo(font, texto, sub, pal):
    t = gradient_text(font, texto, pal[0], pal[2], 7, outline=FERRO)
    s = gradient_text(font, sub, CREME, (0xD8, 0xC8, 0xA8), 3, outline=FERRO)
    faixa = up(contorno(faixa_engrenagens((t.width + 30) // 3, pal), raio=3), 3)
    W = max(t.width, faixa.width)
    img = Image.new('RGBA', (W, t.height + faixa.height + s.height + 2), (0, 0, 0, 0))
    img.alpha_composite(t, ((W - t.width) // 2, 0))
    img.alpha_composite(faixa, ((W - faixa.width) // 2, t.height - 6))
    img.alpha_composite(s, ((W - s.width) // 2, t.height + faixa.height - 2))
    return img


# ---------------------------------------------------------------- ilustrações
def roda_dagua():
    """Roda d'água de madeira girando um eixo que leva a uma caixa de engrenagens de andesita."""
    w, h = 76, 54
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # água caindo e espelho d'água
    for y in range(0, 30):
        d.line((4, y, 9, y), fill=(0x3C, 0x8C, 0xE0, 255) if (y // 2) % 2 else (0x5C, 0xA8, 0xF0, 255))
    d.rectangle((0, 46, 44, 53), fill=(0x2E, 0x7C, 0xC8, 255))
    for x in range(0, 44, 4):
        d.point((x, 46), fill=(0xC8, 0xEC, 0xFF, 255))
    # roda
    cx, cy, r = 22, 30, 17
    for k in range(12):
        a = 2 * math.pi * k / 12
        x0, y0 = cx + (r - 1) * math.cos(a), cy + (r - 1) * math.sin(a)
        x1, y1 = cx + (r + 3) * math.cos(a), cy + (r + 3) * math.sin(a)
        d.line((x0, y0, x1, y1), fill=MADEIRA[0] + (255,), width=3)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=MADEIRA[1] + (255,), width=3)
    d.ellipse((cx - r + 6, cy - r + 6, cx + r - 6, cy + r - 6), outline=MADEIRA[2] + (255,), width=2)
    for k in range(4):
        a = math.pi / 4 + math.pi / 2 * k
        d.line((cx, cy, cx + (r - 2) * math.cos(a), cy + (r - 2) * math.sin(a)), fill=MADEIRA[1] + (255,), width=2)
    # eixo até a caixa
    d.rectangle((cx, cy - 1, 58, cy + 1), fill=ANDESITA[2] + (255,))
    for x in range(cx + 4, 58, 4):
        d.point((x, cy - 1), fill=ANDESITA[0] + (255,))
    # caixa de engrenagens de andesita com engrenagem de latão por cima
    d.rectangle((54, 24, 70, 40), fill=ANDESITA[1] + (255,), outline=ANDESITA[2] + (255,))
    d.rectangle((56, 26, 68, 38), outline=MADEIRA[1] + (255,))
    for x, y in ((55, 25), (69, 25), (55, 39), (69, 39)):
        d.point((x, y), fill=ANDESITA[0] + (255,))
    engrenagem(d, 62, 15, 6, 11, LATAO, fase=0.2)
    d.rectangle((61, 21, 63, 24), fill=ANDESITA[2] + (255,))
    d.rectangle((52, 40, 72, 53), fill=(0x6C, 0xB0, 0x4C, 255))
    d.line((52, 40, 72, 40), fill=(0x8C, 0xD0, 0x5C, 255))
    return up(contorno(img), 5)


def maquinario():
    """Duas engrenagens grandes engrenadas (andesita e latão) com uma pequena de cobre."""
    img = Image.new('RGBA', (60, 44), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    engrenagem(d, 16, 24, 13, 16, ANDESITA, fase=0.0)
    engrenagem(d, 40, 16, 10, 13, LATAO, fase=0.25)
    engrenagem(d, 48, 34, 6, 9, COBRE, fase=0.1)
    return up(contorno(img), 5)


def esteira_caixas():
    """Esteira com caixas de papelão e um sapo-porteiro esperando a entrega."""
    w, h = 96, 34
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 22, 76, 31), radius=4, fill=(0x3A, 0x34, 0x30, 255))
    for x in range(3, 74, 4):
        d.line((x, 23, x + 1, 23), fill=(0x6A, 0x62, 0x5A, 255))
    for x in (5, 38, 71):
        d.ellipse((x - 3, 24, x + 3, 30), fill=ANDESITA[1] + (255,), outline=ANDESITA[2] + (255,))
        d.point((x, 27), fill=MADEIRA[2] + (255,))
    for bx, s in ((8, 12), (30, 10), (50, 13)):
        y = 22 - s
        d.rectangle((bx, y, bx + s, 21), fill=PAPELAO[1] + (255,), outline=PAPELAO[2] + (255,))
        d.rectangle((bx + 1, y + 1, bx + s - 1, y + 2), fill=PAPELAO[0] + (255,))
        d.rectangle((bx + s // 2 - 1, y, bx + s // 2, 21), fill=(0xD8, 0xC8, 0xA0, 255))
    # sapo-porteiro sobre um poste
    fx = 86
    d.rectangle((fx - 2, 20, fx + 2, 33), fill=ANDESITA[2] + (255,))
    d.ellipse((fx - 8, 8, fx + 8, 21), fill=(0x6C, 0xB0, 0x4C, 255))
    d.ellipse((fx - 8, 4, fx - 3, 9), fill=(0x6C, 0xB0, 0x4C, 255))
    d.ellipse((fx + 3, 4, fx + 8, 9), fill=(0x6C, 0xB0, 0x4C, 255))
    for ox in (-6, 5):
        d.rectangle((fx + ox, 5, fx + ox + 1, 6), fill=FERRO + (255,))
    d.line((fx - 5, 15, fx + 5, 15), fill=(0x3C, 0x70, 0x2C, 255))
    d.ellipse((fx - 5, 15, fx + 5, 20), fill=(0xC8, 0xE8, 0x9C, 255))
    return up(contorno(img), 5)


def locomotiva():
    """Locomotiva a vapor com tênder, sobre trilhos, soltando fumaça."""
    w, h = 110, 50
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # fumaça
    for i, (x, y, r) in enumerate(((22, 10, 4), (30, 6, 5), (40, 4, 6), (52, 5, 5))):
        c = 0xE8 - i * 12
        d.ellipse((x - r, y - r, x + r, y + r), fill=(c, c, c, 255))
    # trilho
    for x in range(0, w, 6):
        d.rectangle((x, 45, x + 3, 47), fill=MADEIRA[2] + (255,))
    d.line((0, 44, w, 44), fill=ANDESITA[0] + (255,), width=2)
    # caldeira e cabine
    d.rectangle((10, 22, 56, 36), fill=(0x2E, 0x34, 0x3C, 255))
    d.line((10, 22, 56, 22), fill=(0x5A, 0x64, 0x70, 255))
    for x in (24, 40):
        d.rectangle((x, 21, x + 1, 36), fill=LATAO[1] + (255,))
    d.rectangle((18, 12, 24, 22), fill=(0x2E, 0x34, 0x3C, 255))
    d.rectangle((16, 11, 26, 13), fill=LATAO[1] + (255,))
    d.rectangle((44, 18, 48, 22), fill=LATAO[1] + (255,))
    d.rectangle((56, 12, 74, 36), fill=(0xA8, 0x34, 0x2C, 255))
    d.rectangle((54, 10, 76, 13), fill=(0x2E, 0x34, 0x3C, 255))
    d.rectangle((60, 16, 70, 23), fill=(0xFF, 0xE0, 0x8C, 255))
    d.line((65, 16, 65, 23), fill=(0xA8, 0x34, 0x2C, 255))
    d.polygon([(10, 36), (4, 42), (14, 42)], fill=(0x5A, 0x64, 0x70, 255))
    d.ellipse((6, 26, 11, 31), fill=(0xFF, 0xF4, 0xB0, 255))
    # tênder
    d.rectangle((78, 20, 104, 36), fill=(0xA8, 0x34, 0x2C, 255))
    d.rectangle((80, 17, 102, 21), fill=(0x2A, 0x26, 0x24, 255))
    d.line((80, 28, 102, 28), fill=LATAO[1] + (255,))
    d.rectangle((75, 33, 79, 34), fill=FERRO + (255,))
    # rodas
    for x, r in ((20, 6), (36, 6), (52, 6), (66, 4), (84, 4), (98, 4)):
        d.ellipse((x - r, 43 - 2 * r, x + r, 43), fill=(0x22, 0x22, 0x26, 255), outline=ANDESITA[1] + (255,))
        d.point((x, 43 - r), fill=LATAO[1] + (255,))
    d.line((20, 37, 52, 37), fill=ANDESITA[0] + (255,), width=2)
    return up(contorno(img), 5)


def relogio_estacao():
    """Relógio de estação de dupla face pendurado num suporte de latão."""
    img = Image.new('RGBA', (30, 34), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle((14, 0, 15, 6), fill=LATAO[2] + (255,))
    d.rectangle((8, 5, 21, 7), fill=LATAO[1] + (255,))
    d.ellipse((3, 7, 26, 30), fill=LATAO[1] + (255,))
    d.ellipse((5, 9, 24, 28), fill=CREME + (255,))
    for k in range(12):
        a = 2 * math.pi * k / 12
        d.point((14.5 + 8 * math.cos(a), 18.5 + 8 * math.sin(a)), fill=FERRO + (255,))
    d.line((14, 18, 14, 12), fill=FERRO + (255,), width=1)
    d.line((14, 18, 19, 20), fill=FERRO + (255,), width=1)
    d.point((14, 18), fill=(0xC8, 0x3C, 0x32, 255))
    return up(contorno(img), 6)


def trilho_rodape(w=150):
    """Faixa de trilho com dormentes e brita, para o rodapé."""
    img = Image.new('RGBA', (w, 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 6, w - 1, 11), fill=(0x8A, 0x84, 0x7C, 255))
    for x in range(0, w, 3):
        d.point((x, 7 + (x * 7) % 4), fill=(0xB0, 0xAA, 0xA0, 255))
    for x in range(1, w, 7):
        d.rectangle((x, 3, x + 3, 9), fill=MADEIRA[2] + (255,))
    for y in (3, 8):
        d.line((0, y, w - 1, y), fill=ANDESITA[0] + (255,))
        d.line((0, y + 1, w - 1, y + 1), fill=ANDESITA[2] + (255,))
    return up(contorno(img, raio=3), 5)


def main():
    os.makedirs(OUT, exist_ok=True)
    font = McFont()
    for arq, texto, sub, pal in TITULOS:
        titulo(font, texto, sub, pal).save(os.path.join(OUT, arq + '.png'))
    for arq, texto, tipo, pal in PLACAS:
        placa(font, texto, tipo, pal).save(os.path.join(OUT, arq + '.png'))
    roda_dagua().save(os.path.join(OUT, 'roda_dagua.png'))
    maquinario().save(os.path.join(OUT, 'maquinario.png'))
    esteira_caixas().save(os.path.join(OUT, 'esteira.png'))
    locomotiva().save(os.path.join(OUT, 'locomotiva.png'))
    relogio_estacao().save(os.path.join(OUT, 'relogio.png'))
    trilho_rodape().save(os.path.join(OUT, 'trilho.png'))
    for f in sorted(os.listdir(OUT)):
        print('%-24s %s' % (f, Image.open(os.path.join(OUT, f)).size))


if __name__ == '__main__':
    main()
