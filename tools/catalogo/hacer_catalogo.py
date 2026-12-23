#!/usr/bin/env python3
"""Catálogo y Lista Mayorista B2B en PDF, formato celular (página de 150 x 266 mm).
Uso: python3 tools/catalogo/hacer_catalogo.py [salida.pdf]
Lee comercios-k7m2/data.json, la misma data que la web de comercios: correrlo después de tools/generar_b2b.py.
Necesita Playwright con Chromium, Pillow y numpy. Los logos en buena calidad están en tools/catalogo/logos
(si falta el de una marca nueva, usa el de img/marcas)."""
import json, html, re, sys, os, tempfile
from PIL import Image
import numpy as np
K = os.path.dirname(os.path.abspath(__file__)) + '/'; R = os.path.abspath(K + '../..') + '/'; IMG = R + 'img/'; F = K + 'fuentes/'; L3 = K + 'logos/'; T3 = tempfile.mkdtemp() + '/'
SAL = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'Catalogo_y_Lista_Mayorista_B2B_DeliQueSi.pdf')
D = json.load(open(R + 'comercios-k7m2/data.json')); P = D['products']; B = {b['b']: b for b in D['brands']}; BO = {b['b']: i for i, b in enumerate(D['brands'])}
for p in P:   # fotos sin el margen blanco, para que llenen la tarjeta
    if p.get('img'):
        im = Image.open(IMG + p['img']).convert('RGB'); ys, xs = np.where(np.array(im).min(axis=2) < 246)
        im.crop((max(0, xs.min() - 5), max(0, ys.min() - 5), min(im.width, xs.max() + 6), min(im.height, ys.max() + 6))).save(T3 + p['img'], quality=90)
esc = html.escape
fm = lambda n: '$ ' + f'{round(n):,}'.replace(',', '.')
usd = lambda x: 'USD ' + f'{x:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
SECC = [('Almacén', '', 'Almacén gourmet', 'g217bf2e7.jpg', ['Quesos', 'Fiambres ibéricos', 'Snacks', 'Hummus', 'Mermeladas y dulces', 'Chutneys', 'Galletitas', 'Chocolates', 'Café', 'Salsas y aderezos', 'Aceites y vinagres', 'Especias', 'Pastas y sémola', 'Sopas y conservas']),
        ('Bebidas', 'Sin alcohol', 'Bebidas sin alcohol', '', ['Aguas Perrier', 'Jugos', 'Refrescos', 'Tónicas y mixers', 'Jarabes para coctelería']),
        ('Bebidas', 'Con alcohol', 'Bebidas con alcohol', '', ['James Deakin y Camaradas', 'Vermut', 'Hidromiel', 'Vinos y champagne', 'Licores', 'Vodkas y premezclas', 'Piscos', 'Rones', 'Bitters', 'Gins importados', 'Cervezas']),
        ('Regalería', '', 'Regalería', '', ['Estuches, vasos y merchandising'])]
BAN = {'Almacén gourmet': ['2Q10234', '1ADE0442', '1DYM0326', '1Snacks0092'], 'Bebidas sin alcohol': ['3S-ALC0196', '3SALC0075', '3S-ALC0185'], 'Bebidas con alcohol': ['tm-rosso', 'ta-estate', '3ALC0159', '3ALC0883'], 'Regalería': ['1DYM0147', '1DYM0323']}
FILL = {'Almacén gourmet': ('jd_band.jpg', '50% 50%', 'James Deakin'), 'Bebidas sin alcohol': ('gk_nordica_p.jpg', '50% 60%', 'Golden Kragë'), 'Bebidas con alcohol': ('cam_grappa_p.jpg', '50% 55%', 'Camaradas'), 'Regalería': ('gk_viking_p.jpg', '50% 55%', 'Golden Kragë')}
byid = {p['id']: p for p in P}; seen = set(); byid.get('jd-remera', {})['s'] = 'Talle a elección'
def lsrc(b):
    if not B[b].get('l'): return None
    f = L3 + os.path.splitext(B[b]['l'])[0] + '.jpg'
    return f if os.path.exists(f) else IMG + 'marcas/' + os.path.splitext(B[b]['l'])[0] + '.webp'
def logo(b, cls=''):
    s = lsrc(b); bg = B[b].get('bg')
    return f'<img class="{cls}{" bg" if bg else ""}" src="{s}" alt="{esc(b)}">' if s else f'<span class="lt {cls}">{esc(b)}</span>'
def tile(b, wide=False):
    bg = B[b].get('bg'); a = '' if b in seen else f' id="m-{B[b]["k"]}"'; seen.add(b)
    return f'<div class="lo{" w" if wide else ""}"{a} style="{f"background:{bg}" if bg else ""}">{logo(b)}</div>'
def card(p):
    u = p['mon'] == 'USD'; f = usd if u else fm; m = 1 - p['pb'] / p['pvp'] if p.get('pvp') else None
    im = f'<img src="{T3}{p["img"]}">' if p.get('img') else f'<div class="ni">{logo(p["b"])}</div>'
    s = ' · '.join(x for x in [p.get('s') or '', f'Caja x {p["uxb"]}' if p.get('uxb') else ''] if x)
    return f'''<div class="c"><div class="tp">{logo(p["b"], "lg")}{f'<span class="mg"><small>Margen PVP</small>{round(m * 100)}%</span>' if m is not None else ''}</div>
<div class="ph">{im}{'<i class="fr">Frío</i>' if p.get('frio') else ''}</div><div class="n">{esc(p["n"])}</div><div class="s">{esc(s)}</div>
<div class="bt"><div class="pr"><b>{f(p["pb"])}</b>{'<small>por kilo</small>' if u else ''}<span>{"PVP " + f(p["pvp"]) if p.get("pvp") else ""}</span></div><div class="qt">Cant.<i></i></div></div></div>'''
GAP, HS, HR, HW, HB, BODY = 2.5, 10.5, 56.5, 27, 36, 251
pages = []
def flush(blocks, sec, fill=0):
    if blocks: pages.append((sec, blocks, fill))
for cat, grp, name, _, subs in SECC:
    ps = [p for p in P if p['cat'] == cat and p.get('grp', '') == grp]; cur = [f'<div class="ban"><h2>{esc(name)}</h2><div>{"".join(f"<img src={T3}{byid[i]["img"]}>" for i in BAN[name][:3] if i in byid)}</div></div>']; used = HB
    falta = {p['sub'] for p in ps} - set(subs); assert not falta, falta
    for sb in subs:
        sp = [p for p in ps if p['sub'] == sb]
        if not sp: continue
        brands = sorted({p['b'] for p in sp}, key=BO.get); cells = []; ncell = sum(1 + sum(q['b'] == b for q in sp) for b in brands); blocks = []
        for k, b in enumerate(brands):
            bp = sorted([p for p in sp if p['b'] == b], key=lambda p: p['n'])
            if k == 0 and ncell % 2: blocks.append(('w', tile(b, True)))
            else: cells.append(tile(b))
            cells += [card(p) for p in bp]
        blocks += [('r', f'<div class="row">{cells[i]}{cells[i + 1]}</div>') for i in range(0, len(cells), 2)]
        first = [HS] + ([HW, HR] if blocks[0][0] == 'w' else [HR]); need = sum(first) + GAP * len(first)
        if cur and used + need > BODY: flush(cur, name); cur, used = [], 0
        cur.append(f'<h3>{esc(sb)}</h3>'); used += HS + (GAP if used else 0)
        for i, (t, h) in enumerate(blocks):
            hh = HW if t == 'w' else HR
            if used + GAP + hh > BODY: flush(cur, name); cur, used = [], -GAP
            cur.append(h); used += GAP + hh
    flush(cur, name, max(0, BODY - used - GAP))
# --- portada: el muro de marcas del flyer
def wt(b): bg = B[b].get('bg'); return f'<a class="t" href="#m-{B[b]["k"]}" style="{f"background:{bg}" if bg else ""}">{logo(b)}</a>'
wall = ''; g = ''
for b in D['brands']:
    if b['g'] != g: g = b['g']; wall += f'<div class="t lab">{esc(g)}</div>'
    wall += wt(b['b'])
wall += '<div class="t lab">y seguimos sumando</div>'
I = {'t': '<path d="M2 8h17v15H2zM19 13h7l5 5v5H19z"/><circle cx="9" cy="25" r="3"/><circle cx="25" cy="25" r="3"/>', 'd': '<circle cx="16.500" cy="16.500" r="14"/><path d="M21 11.500c-1-1.600-2.600-2.200-4.600-2.200-2.600 0-4.600 1.200-4.600 3.500 0 5 9.600 2.300 9.600 7.200 0 2.300-2 3.600-4.800 3.600-2.300 0-4-.8-5-2.500M16.500 6.500v20"/>', 'c': '<rect x="2" y="8" width="29" height="17" rx="2"/><circle cx="16.500" cy="16.500" r="4"/><path d="M6.500 12.500v.1M26.500 20.500v.1"/>', 'b': '<path d="M4 11l12.500-6L29 11v12l-12.500 6L4 23zM4 11l12.500 6L29 11M16.500 17v12"/>'}
mi = D['min']
COND = [('t', 'Envío sin cargo', 'CABA y GBA'), ('d', 'Precio final', f'desde el {D["v"][:5]}'), ('c', 'Pagás al recibir', 'efectivo o transferencia'), ('b', f'Mínimo {fm(min(m["m"] for m in mi))}', f'{fm(max(m["m"] for m in mi))} en CABA y resto del GBA')]
cond = ''.join(f'<div><svg viewBox="0 0 33 33">{I[i]}</svg><b>{t}</b><span>{s}</span></div>' for i, t, s in COND)
cont = [c.split(' ', 1) for c in D['contactos'].split(' · ')]
ct = ''.join(f'<a href="https://wa.me/{re.sub(r"[^0-9]", "", t)}"><b>{n}</b>{t.replace("+54 9 ", "")}</a>' for n, t in cont)
WEB = 'https://deliquesi.github.io/comercios-k7m2/'
out = f'''<section class="pg cov"><div class="hd"><div><div class="k">Catálogo y Lista Mayorista B2B</div><h1>Deli <em>Que Sí</em></h1><p>para tu comercio</p></div><img src="{IMG}jd_label.jpg"></div>
<div class="wall">{wall}</div><div class="cond">{cond}</div><div class="ct">{ct}</div></section>'''
for n, (sec, bl, fill) in enumerate(pages, 2):
    f = ''
    if fill > 42: im, pos, b = FILL[sec]; f = f'<div class="fill" style="background-image:url({IMG}{im});background-position:{pos}"></div>'
    out += f'<section class="pg"><div class="bd{" cor" if fill > 42 else ""}">{"".join(bl)}{f}</div><footer><span>{esc(sec)}</span><a href="https://wa.me/5491156253726">WhatsApp 11 5625-3726</a><span>{n}</span></footer></section>'
out += f'''<section class="pg end"><img class="im" src="{IMG}hero_gin.jpg"><div class="bx"><h2>Pedí desde el celular</h2><a href="{WEB}"><img src="{K}qr_b2b.svg"></a><div class="ct">{ct}</div><p>Beber con moderación. Prohibida la venta de bebidas alcohólicas a menores de 18 años. Precios finales por unidad para comercios, sujetos a stock. Pedido mínimo: {"; ".join(f"{fm(m['m'])} en {esc(m['z'])}" for m in mi)}.</p></div></section>'''
css = f'''
@font-face{{font-family:Abril;src:url({F}abril-fatface-latin-400-normal.woff2)}}
@font-face{{font-family:Cinzel;font-weight:700;src:url({F}cinzel-latin-700-normal.woff2)}}
{"".join(f"@font-face{{{{font-family:Hanken;font-weight:{w};src:url({F}hanken-grotesk-latin-{w}-normal.woff2)}}}}".replace("{{","{").replace("}}","}") for w in (400,600,700,800))}
@page{{size:150mm 266mm;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font:10pt/1.25 Hanken,sans-serif;color:#141b2e;-webkit-print-color-adjust:exact;print-color-adjust:exact}}a{{color:inherit;text-decoration:none}}
.pg{{width:150mm;height:266mm;position:relative;overflow:hidden;break-after:page;background:#eceeee;padding:5mm 5mm 0}}.pg:last-child{{break-after:auto}}
.bd{{height:{BODY}mm;display:flex;flex-direction:column;gap:{GAP}mm}}
footer{{position:absolute;left:0;right:0;bottom:0;height:7.5mm;background:#0f1933;color:#fff;display:flex;justify-content:space-between;align-items:center;padding:0 5mm;font-size:9pt}}footer a{{color:#ecc869;font-weight:700}}
.ban{{flex:none;height:{HB}mm;background:radial-gradient(120% 160% at 90% 0%,#25398a 0%,#14224d 45%,#0b1430 100%);border-radius:4mm;color:#ecc869;display:flex;align-items:center;justify-content:space-between;padding:0 4mm 0 6mm;gap:3mm}}
.ban h2{{font:400 25pt/1 Abril;width:52mm;flex:none}}.ban div{{display:flex;gap:2mm;justify-content:flex-end}}.ban img{{height:28mm;width:21mm;object-fit:contain;background:#fff;border-radius:2.5mm;padding:1mm}}
h3{{flex:none;height:{HS}mm;font:400 18pt/1 Abril;color:#0f1933;border-bottom:.7mm solid #ecc869;display:flex;align-items:flex-end;padding-bottom:1.6mm}}
.row{{flex:1 1 {HR}mm;max-height:104mm;display:grid;grid-template-columns:1fr 1fr;gap:{GAP}mm;min-height:0}}
.cor .row{{max-height:70mm}}.lo{{background:#fff;border:1mm solid #ecc869;border-radius:3.5mm;display:flex;align-items:center;justify-content:center;padding:6mm;min-height:0;overflow:hidden}}.lo img{{width:100%;height:100%;object-fit:contain;max-height:36mm}}
.lo.w{{flex:none;height:{HW}mm;padding:3.5mm 14mm}}.lt{{font:400 21pt/1.05 Abril;color:#0f1933;text-align:center}}
.c{{background:#fff;border:.3mm solid #d6dae1;border-radius:3.5mm;padding:2.2mm 2.8mm 2.4mm;display:flex;flex-direction:column;min-height:0;overflow:hidden}}
.tp{{display:flex;justify-content:space-between;align-items:flex-start;height:8.5mm;flex:none;position:relative;z-index:1}}.tp .lg{{height:8.5mm;max-width:29mm;object-fit:contain;object-position:left center}}.tp .lg.bg{{border-radius:1mm}}.tp .lt{{font-size:10pt;text-align:left;max-width:30mm}}
.mg{{background:#1c8a4a;color:#fff;font:800 12.5pt/1 Hanken;border-radius:2mm;padding:1mm 1.8mm;text-align:center}}.mg small{{display:block;font:700 5.6pt/1 Hanken;text-transform:uppercase;margin-bottom:.6mm}}
.ph{{flex:1 1 0;min-height:0;position:relative;margin:1.2mm 0 1mm}}.ph img{{width:100%;height:100%;object-fit:contain}}.ph .ni{{height:100%;padding:3mm 8mm}}.fr{{position:absolute;left:0;bottom:0;background:#d9ecff;color:#0b4a8b;font:800 7.5pt/1 Hanken;font-style:normal;text-transform:uppercase;padding:.9mm 1.6mm;border-radius:1mm}}
.n{{font-weight:800;font-size:11.4pt;line-height:1.1;flex:none;max-height:3.35em;overflow:hidden}}.s{{font-size:9pt;color:#59627a;flex:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.bt{{display:flex;justify-content:space-between;align-items:flex-end;margin-top:1mm;flex:none}}.pr b{{font-weight:800;font-size:16.5pt;line-height:1;color:#d6401a;letter-spacing:-.01em}}.pr small{{font-size:7.5pt;color:#59627a;margin-left:1mm}}.pr span{{display:block;font-size:9.4pt;font-weight:600;color:#3b4460;margin-top:.5mm}}
.qt{{font:700 8pt/1 Hanken;color:#0f1933;text-align:center}}.qt i{{display:block;width:14mm;height:7.5mm;border:.5mm solid #0f1933;border-radius:1.4mm;margin-top:.7mm}}
.fill{{flex:1 1 0;min-height:0;border-radius:4mm;background-size:cover;background-color:#0f1933}}
.cov{{padding:0;display:flex;flex-direction:column}}.hd{{background:radial-gradient(120% 200% at 85% 0%,#25398a 0%,#14224d 45%,#0b1430 100%);color:#fff;padding:5mm 5mm 4mm 7mm;display:flex;justify-content:space-between;align-items:center;flex:none;height:35mm}}
.hd .k{{font:700 9pt/1 Cinzel;letter-spacing:.06em;color:#ecc869}}.hd h1{{font:400 36pt/1 Abril;margin:1.6mm 0 .6mm}}.hd em{{font-style:normal;color:#ecc869}}.hd p{{font:600 12.5pt/1 Hanken}}.hd img{{height:28mm;mix-blend-mode:lighten}}
.wall{{flex:1;min-height:0;display:grid;grid-template-columns:repeat(6,1fr);grid-auto-rows:1fr;gap:1.6mm;padding:3.2mm 4mm 2.6mm}}.t{{background:#fff;border-radius:2mm;border:.3mm solid #d6dae1;display:flex;align-items:center;justify-content:center;padding:1.3mm 1.7mm;min-height:0;overflow:hidden}}
.t img{{width:100%;height:100%;object-fit:contain}}.t .lt{{font-size:9pt}}.t.lab{{background:#0f1933;color:#ecc869;font:700 7.4pt/1.12 Cinzel;text-align:center;padding:1mm}}
.cond{{flex:none;display:grid;grid-template-columns:repeat(4,1fr);gap:1.6mm;padding:0 4mm}}.cond div{{background:#fff;border-radius:2.5mm;text-align:center;padding:2.6mm 1mm 2.6mm;line-height:1.12}}.cond svg{{width:15.5mm;height:15.5mm;stroke:#8d6a14;fill:none;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}}.cond b{{display:block;font-size:12.2pt;color:#0f1933;margin:.6mm 0 .5mm;letter-spacing:-.01em}}.cond span{{font-size:10pt;color:#59627a;display:block}}
.ct{{flex:none;display:grid;grid-template-columns:repeat(3,1fr);margin-top:2.6mm;background:#0f1933;color:#fff;padding:2.8mm 4mm;text-align:center;font:700 11.5pt/1.15 Hanken}}.ct b{{display:block;color:#ecc869;font-size:9.5pt}}
.end{{padding:0;background:#0b1430}}.end .im{{position:absolute;left:0;top:0;width:100%;height:135mm;object-fit:cover;object-position:50% 40%}}.end .bx{{position:absolute;left:0;right:0;bottom:0;height:139mm;background:#fff;border-radius:8mm 8mm 0 0;text-align:center;padding:9mm 8mm}}.end h2{{font:400 27pt/1 Abril;color:#0f1933}}.end .bx img{{width:62mm;margin:5mm auto 1mm;display:block}}.end .ct{{border-radius:3mm}}.end p{{font-size:7.6pt;color:#59627a;margin-top:4mm;line-height:1.3}}
'''
open(T3 + 'catalogo.html', 'w', encoding='utf-8').write(f'<!DOCTYPE html><html lang="es-AR"><head><meta charset="utf-8"><title>Catálogo y Lista Mayorista B2B · Deli Que Sí</title><style>{css}</style></head><body>{out}</body></html>')
print('páginas', len(pages) + 2, 'productos', sum(b.count('class="c"') for _, bl, _ in pages for b in bl), 'logos', sum(b.count('class="lo') for _, bl, _ in pages for b in bl), 'rellenos', [round(f) for _, _, f in pages if f > 42])
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(); g.goto('file://' + T3 + 'catalogo.html'); g.wait_for_timeout(2500)
    print('imágenes rotas', g.evaluate("[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)"))
    print('textos cortados', g.evaluate("[...document.querySelectorAll('.c')].filter(c=>c.scrollHeight>c.clientHeight+1||c.querySelector('.n').scrollHeight>c.querySelector('.n').clientHeight+2||c.querySelector('.s').scrollWidth>c.querySelector('.s').clientWidth+1).map(c=>c.querySelector('.n').textContent+' | '+c.querySelector('.s').textContent)"))
    g.pdf(path=SAL, prefer_css_page_size=True, print_background=True); b.close()
print('listo', SAL, round(os.path.getsize(SAL) / 1e6, 1), 'MB')
