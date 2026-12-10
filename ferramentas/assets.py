import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S, R = sys.argv[1], sys.argv[2]; O = R + '/docs/img/'; W = 'C:/Windows/Fonts/'
title = Image.open(S + '/newtex/TitleBG.png').convert('RGB')
a = np.array(title); paper = tuple(int(x) for x in np.median(a.reshape(-1, 3), 0))
rng = np.random.default_rng(7)

def paper_bg(w, h):
    n = rng.normal(0, 7, (h // 4, w // 4, 1)).repeat(3, 2)
    base = np.clip(np.array(paper, float) + n, 0, 255).astype(np.uint8)
    return Image.fromarray(base).resize((w, h), Image.NEAREST).filter(ImageFilter.GaussianBlur(0.6))

RED, GRN, PUR, INK = (231, 141, 133), (138, 188, 122), (163, 154, 212), (24, 22, 20)
def stripes(d, x0, x1, y, gap=22, th=11):
    for i, c in enumerate((RED, GRN, PUR)): d.rectangle([x0, y + i * gap, x1, y + i * gap + th], fill=c)

def font(f, s): return ImageFont.truetype(W + f, s)

# ---- banner 1280x640 ----
B = paper_bg(1280, 640); d = ImageDraw.Draw(B)
shot = title.resize((640, 480), Image.NEAREST)
stripes(d, 0, 1280, 40); stripes(d, 0, 1280, 560)
B.paste(shot, (600, 112)); d.rectangle([600, 112, 1239, 591], outline=INK, width=4)
d.text((60, 150), 'Fatum Betula', font=font('BOD_CBI.TTF', 118), fill=INK)
d.rounded_rectangle([60, 300, 520, 380], 18, fill=INK)
d.text((290, 340), 'TRADUÇÃO PT-BR', font=font('BOD_CB.TTF', 56), fill=paper, anchor='mm')
d.text((62, 410), 'Português do Brasil', font=font('BOD_CBI.TTF', 46), fill=INK)
d.text((62, 470), 'textos, menus e imagens • sem mods', font=font('BOD_CBI.TTF', 30), fill=(80, 74, 66))
B.save(O + 'banner.png', optimize=True)

# ---- antes / depois ----
def compare(name, out):
    o = Image.open(f'{S}/tex/{name}__320x240.png').convert('RGBA'); n = Image.open(f'{S}/newtex/{name}.png').convert('RGBA')
    bgc = Image.new('RGBA', o.size, (20, 20, 20, 255)); o = Image.alpha_composite(bgc, o).convert('RGB'); n = Image.alpha_composite(bgc, n).convert('RGB')
    z = 2; w, h = 320 * z, 240 * z
    C = paper_bg(w * 2 + 60, h + 110); d = ImageDraw.Draw(C)
    for i, (im, lab) in enumerate(((o, 'Original (inglês)'), (n, 'Traduzido (PT-BR)'))):
        x = 20 + i * (w + 20); C.paste(im.resize((w, h), Image.NEAREST), (x, 80)); d.rectangle([x, 80, x + w - 1, 80 + h - 1], outline=INK, width=3)
        d.text((x + w // 2, 42), lab, font=font('BOD_CBI.TTF', 40), fill=INK, anchor='mm')
    stripes(d, 0, C.width, h + 88, gap=8, th=4)
    C.save(O + out, optimize=True)
for nm, out in [('TitleBG', 'antes-depois-titulo.png'), ('OptionsUI_3', 'antes-depois-opcoes.png'), ('MainUI2', 'antes-depois-pausa.png'), ('EpilepsyWarning', 'antes-depois-aviso.png')]:
    compare(nm, out)

# ---- prints do jogo (recorta as barras pretas) ----
for src, out in [('w0', 'primeira-frase.png'), ('p_titulo', 'tela-titulo.png'), ('p_opcoes', 'opcoes.png'), ('p_pausa', 'pausa.png'), ('s1', 'salvar.png'), ('p_aviso', 'aviso.png')]:
    im = Image.open(f'{S}/out/{src}.png').convert('RGB'); g = np.array(im).max(2)
    cols = np.where(g.max(0) > 25)[0]
    if src == 'w0': im = im.crop((100, 0, im.width - 100, im.height))
    elif len(cols): im = im.crop((cols[0], 0, cols[-1] + 1, im.height))
    if im.width > 1100: im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
    im.save(O + out, optimize=True)
print('ok')
