# Recria texturas do Fatum Betula com texto em PT-BR, mantendo fonte, tamanho, cor e posicao do original.
import sys, os, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W = 'C:/Windows/Fonts/'
SS = 4  # supersampling

def lum(a): return 0.299*a[...,0] + 0.587*a[...,1] + 0.114*a[...,2]

def detect(rgb, box, mode, t, med=21):
    x0,y0,x1,y1 = box
    L = lum(rgb.astype(np.float32))
    bg = cv2.medianBlur(np.clip(L,0,255).astype(np.uint8), med).astype(np.float32)
    d = (L-bg) if mode=='light' else (bg-L)
    m = np.zeros(L.shape, np.uint8)
    m[y0:y1, x0:x1] = (d[y0:y1, x0:x1] > t).astype(np.uint8)
    return m

def glyph_mask(txt, font, size, shear):
    ft = ImageFont.truetype(font, size)
    asc, desc = ft.getmetrics()
    w = int(ft.getlength(txt)) + size*2
    h = asc + desc + size
    im = Image.new('L', (w, h), 0)
    ImageDraw.Draw(im).text((size//2, size//2), txt, font=ft, fill=255)
    base = size//2 + asc
    if shear:
        # inclina em torno da linha de base
        im = im.transform((w + int(h*shear), h), Image.AFFINE, (1, shear, -shear*base, 0, 1, 0), Image.BICUBIC)
    return im, base

def place(spec, rgb_shape):
    """devolve mascara (H*SS, W*SS) do texto PT posicionado como o original"""
    H, Wd = rgb_shape[:2]
    B = spec['_bbox']  # bbox do texto original (x0,y0,x1,y1) em px
    big = 240
    sh = spec.get('shear', 0)
    en, enb = glyph_mask(spec['en'], spec['font'], big, 0)
    pt, ptb = glyph_mask(spec['pt'], spec['font'], big, 0)
    eb = en.getbbox(); pb = pt.getbbox()
    Bh = B[3]-B[1]; Bw = (B[2]-B[0]) - sh*Bh   # largura sem a inclinacao
    scale = Bh / (eb[3]-eb[1]) * spec.get('scale_mul', 1.0)
    sx = Bw / ((eb[2]-eb[0])*scale) * spec.get('sx_mul', 1.0)
    y_base = B[3] - (eb[3]-enb) * scale          # linha de base do original
    # limite vertical (acentos/cedilha)
    fv = spec.get('fit_v')
    if fv:
        T = (pb[3]-pb[1])*scale; A = fv[1]-fv[0]
        if T > A:
            k = A / T; scale *= k; sx /= 1  # mantem proporcao horizontal
        ptop = y_base - (ptb-pb[1])*scale; pbot = y_base + (pb[3]-ptb)*scale
        if ptop < fv[0]: y_base += fv[0]-ptop
        elif pbot > fv[1]: y_base -= pbot-fv[1]
    pw = (pb[2]-pb[0]) * scale * sx
    ph = (pb[3]-pb[1]) * scale
    maxw = spec.get('maxw'); minw = spec.get('minw')
    if maxw and pw + sh*ph > maxw:
        f = (maxw - sh*ph) / pw; sx *= f; pw *= f
    if minw and pw + sh*ph < minw:
        f = (minw - sh*ph) / pw; sx *= f; pw *= f
    top = y_base - (ptb - pb[1]) * scale
    full_w = pw + sh*ph
    al = spec.get('align', 'left')
    if al == 'left': left = B[0]
    elif al == 'right': left = B[2] - full_w
    else: left = (B[0]+B[2])/2 - full_w/2
    left += spec.get('dx', 0); top += spec.get('dy', 0)
    crop = pt.crop(pb)
    tw = max(1, int(round(pw*SS))); th = max(1, int(round(ph*SS)))
    crop = crop.resize((tw, th), Image.LANCZOS)
    if spec.get('flip'):  # reflexo espelhado (texto so em maiusculas)
        crop = crop.transpose(Image.FLIP_TOP_BOTTOM); top = B[1] + spec.get('dy', 0)
    if sh:
        ex = int(round(sh*th)) + 2
        # topo desloca para a direita (italico); base fica no lugar
        crop = crop.transform((tw+ex, th), Image.AFFINE, (1, sh, -sh*th, 0, 1, 0), Image.BICUBIC)
    canvas = Image.new('L', (Wd*SS, H*SS), 0)
    canvas.paste(crop, (int(round(left*SS)), int(round(top*SS))))
    return canvas

def process(src, dst, items, erase_extra=(), dilate=2, inpaint_r=4, preview=None, transparent=False):
    im = Image.open(src).convert('RGBA')
    arr = np.array(im); rgb = arr[..., :3].copy(); alpha = arr[..., 3]
    if transparent:  # texto solto sobre fundo transparente: detecta pelo alfa
        rgb = (rgb.astype(np.float32) * (alpha[..., None]/255.0)).astype(np.uint8)
    H, Wd = rgb.shape[:2]
    total = np.zeros((H, Wd), np.uint8)
    for s in items:
        m = detect(rgb, s['box'], s['mode'], s.get('t', 25), s.get('med', 21))
        ys, xs = np.nonzero(m)
        s['_bbox'] = (xs.min(), ys.min(), xs.max()+1, ys.max()+1) if 'bbox' not in s else s['bbox']
        core = cv2.erode(m, np.ones((2,2), np.uint8))
        sel = core.astype(bool) if core.sum() > 10 else m.astype(bool)
        if 'fg' not in s:
            px = rgb[sel].astype(np.float32)
            Lp = lum(px)
            p = s.get('fg_pct', 80)
            k = Lp >= np.percentile(Lp, p) if s['mode']=='light' else Lp <= np.percentile(Lp, 100-p)
            s['fg'] = tuple(int(v) for v in np.median(px[k], axis=0))
        if s.get('erase', True):
            total |= cv2.dilate(m, np.ones((dilate*2+1, dilate*2+1), np.uint8))
    for b in erase_extra:
        total[b[1]:b[3], b[0]:b[2]] = 1
    bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    clean = cv2.cvtColor(cv2.inpaint(bgr, total*255, inpaint_r, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB)
    out = Image.fromarray(clean).convert('RGBA')
    if transparent:
        out = Image.new('RGBA', (Wd, H), (0, 0, 0, 0))
    for s in items:
        if s.get('pt') is None: continue
        mk = place(s, rgb.shape).resize((Wd, H), Image.LANCZOS)
        if s.get('soft'): mk = mk.filter(ImageFilter.GaussianBlur(s['soft']))
        for sh in s.get('shadows', []):
            dx, dy, col, op, bl = sh
            smk = mk.filter(ImageFilter.GaussianBlur(bl)) if bl else mk
            lay = Image.new('RGBA', (Wd, H), tuple(col)+(0,))
            a = Image.new('L', (Wd, H), 0); a.paste(smk, (dx, dy))
            lay.putalpha(a.point(lambda v: int(v*op)))
            out = Image.alpha_composite(out, lay)
        lay = Image.new('RGBA', (Wd, H), s['fg'] + (0,))
        lay.putalpha(mk.point(lambda v: int(v*s.get('op', 1.0))))
        out = Image.alpha_composite(out, lay)
    o = np.array(out)
    if not transparent: o[..., 3] = alpha  # mantem transparencia original
    Image.fromarray(o).save(dst)
    if preview:
        a = Image.open(src).convert('RGBA'); b = Image.open(dst).convert('RGBA')
        bg = Image.new('RGBA', a.size, (40,40,40,255))
        a = Image.alpha_composite(bg, a); b = Image.alpha_composite(bg, b)
        z = 3; c = Image.new('RGB', (a.width*z*2+8, a.height*z), (255,0,255))
        c.paste(a.convert('RGB').resize((a.width*z, a.height*z), Image.LANCZOS), (0,0))
        c.paste(b.convert('RGB').resize((a.width*z, a.height*z), Image.LANCZOS), (a.width*z+8, 0))
        c.save(preview)
    return items
