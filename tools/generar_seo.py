#!/usr/bin/env python3
"""Genera las páginas para buscadores y asistentes de IA a partir de data/catalogo.json.

Uso (desde la raíz del repo):  python3 tools/generar_seo.py
Escribe: productos.html (catálogo en HTML plano), llms.txt, sitemap.xml y catalogo-meta.csv (feed para Meta/WhatsApp).
Correrlo cada vez que cambia data/catalogo.json.
"""
import json, html, csv, datetime, os
BASE = 'https://deliquesi.github.io'
WA = '5491156253726'
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
d = json.load(open('data/catalogo.json', encoding='utf-8'))
P, F = d['products'], d['fams']
hoy = datetime.date.today().isoformat()
fm = lambda x: '$' + f'{x:,}'.replace(',', '.')
def precio(p): return (f"USD {p['p']} por kg" if p.get('usd') else fm(p['p']))
mins = '; '.join(f"{m['z']}: {fm(m['m'])}" for m in d.get('min', []))
DESC = ('Deli Que Sí es un almacén gourmet a domicilio en Buenos Aires (CABA y GBA): más de 260 productos importados y de autor, '
        'gin James Deakin (distribuidor y representante oficial), vermut Testa Matta, hidromiel Golden Kragë, vinos Tierras Altas, chocolates, '
        'mermeladas, snacks para picada, jamón ibérico, regalería y combos armados para brindar, para la picada y para regalar. Pedidos por WhatsApp, envío sin cargo a CABA y GBA.')

# productos.html
esc = html.escape
secs, items = [], []
for f in F:
    ps = [p for p in P if p['f'] == f['f']]
    if not ps: continue
    li = []
    for p in ps:
        txt = p.get('sd') or p.get('d') or ''
        li.append(f'<li id="p-{esc(p["id"])}"><img src="img/{esc(p["i"])}" alt="{esc(p["b"])} {esc(p["n"])}" width="88" height="88" loading="lazy">'
                  f'<div><h3><a href="./#p-{esc(p["id"])}">{esc(p["n"])}</a></h3><p class="m">{esc(p["b"])} · {esc(p.get("s",""))}'
                  f'{" · " + esc(p["o"]) if p.get("o") else ""}</p>{"<p>" + esc(txt) + "</p>" if txt else ""}'
                  f'<p class="pr">{precio(p)}{" <s>" + fm(p["pa"]) + "</s>" if p.get("pa") else ""}</p></div></li>')
        items.append({'@type': 'Product', 'name': f'{p["b"]} {p["n"]}'.strip(), 'brand': {'@type': 'Brand', 'name': p['b']},
                      'image': f'{BASE}/img/{p["i"]}', 'description': (txt or p.get('s', ''))[:300], 'sku': p['id'],
                      'url': f'{BASE}/#p-{p["id"]}', 'category': f['name'],
                      'offers': {'@type': 'Offer', 'price': p['p'], 'priceCurrency': 'USD' if p.get('usd') else 'ARS',
                                 'availability': 'https://schema.org/InStock', 'url': f'{BASE}/#p-{p["id"]}'}})
    secs.append(f'<section><h2>{esc(f["name"])}</h2><p class="fd">{esc(f.get("desc",""))}</p><ul>{"".join(li)}</ul></section>')
ld = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'OnlineStore', '@id': BASE + '/#tienda', 'name': 'Deli Que Sí', 'url': BASE + '/', 'description': DESC,
     'slogan': 'Cosas ricas que merecen un sí', 'telephone': '+54 9 11 5625-3726', 'logo': BASE + '/img/apple-touch-icon.png',
     'image': BASE + '/img/og.jpg', 'areaServed': [{'@type': 'City', 'name': 'Ciudad Autónoma de Buenos Aires'},
                                                  {'@type': 'AdministrativeArea', 'name': 'Gran Buenos Aires'}],
     'contactPoint': {'@type': 'ContactPoint', 'telephone': '+54 9 11 5625-3726', 'contactType': 'ventas', 'availableLanguage': 'es'},
     'paymentAccepted': 'Transferencia, efectivo, Mercado Pago'},
    {'@type': 'ItemList', 'name': 'Productos de Deli Que Sí', 'numberOfItems': len(items),
     'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'item': it} for i, it in enumerate(items)]}]}
page = f'''<!DOCTYPE html><html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Todos los productos · Deli Que Sí, almacén gourmet a domicilio en CABA y GBA</title>
<meta name="description" content="{esc(DESC)}"><link rel="canonical" href="{BASE}/productos.html">
<meta property="og:title" content="Todos los productos · Deli Que Sí"><meta property="og:description" content="{esc(DESC)}">
<meta property="og:image" content="{BASE}/img/og.jpg"><meta property="og:url" content="{BASE}/productos.html">
<link rel="icon" type="image/png" href="img/favicon.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>body{{margin:0;font:16px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#141b2e;background:#eaecec}}
header{{background:#0f1933;color:#fff;padding:28px 16px}}header a{{color:#ecc869}}.w{{max-width:980px;margin:0 auto;padding:0 16px}}
h1{{font:400 2.2rem Georgia,serif;margin:0}}h1 em{{color:#ecc869;font-style:normal}}h2{{font:400 1.6rem Georgia,serif;color:#0f1933;margin:32px 0 4px}}
.fd{{color:#59627a;margin:0 0 12px}}ul{{list-style:none;padding:0;margin:0;display:grid;gap:10px}}li{{display:flex;gap:14px;background:#fff;border-radius:12px;padding:12px}}
li img{{border-radius:8px;object-fit:contain;background:#fff;flex:none}}h3{{font-size:1rem;margin:0}}h3 a{{color:#141b2e}}li p{{margin:2px 0;font-size:.9rem;color:#59627a}}
.pr{{color:#d6401a!important;font-weight:700;font-size:1rem!important}}.pr s{{color:#8a93a8;font-weight:400}}footer{{padding:32px 16px;color:#59627a;font-size:.85rem}}</style></head>
<body><header><div class="w"><h1>Deli <em>Que Sí</em></h1><p>Cosas ricas que merecen un sí. Almacén gourmet a domicilio en CABA y GBA.</p>
<p><a href="./">Ir a la tienda y armar el pedido</a> · WhatsApp <a href="https://wa.me/{WA}">11 5625-3726</a></p></div></header>
<main class="w"><p>{esc(DESC)} Pedido mínimo: {esc(mins)}. Entrega en menos de una semana. Pago por transferencia, en efectivo al recibir o con Mercado Pago. Precios vigentes desde el {esc(d.get("v",""))}.</p>
{"".join(secs)}</main><footer class="w">Beber con moderación. Prohibida la venta de bebidas alcohólicas a menores de 18 años. Actualizado el {hoy}.</footer></body></html>'''
open('productos.html', 'w', encoding='utf-8').write(page)

# llms.txt
L = ['# Deli Que Sí', '', f'> {DESC}', '',
     '- Tienda y pedidos: ' + BASE + '/ (el pedido se arma en la web y se envía por WhatsApp)',
     '- Lista completa de productos con precios: ' + BASE + '/productos.html',
     '- WhatsApp: +54 9 11 5625-3726 (https://wa.me/' + WA + ')',
     f'- Zona: CABA y Gran Buenos Aires, envío sin cargo. Pedido mínimo: {mins}. Retiro en San Isidro sin mínimo.',
     '- Pago: transferencia, efectivo al recibir o Mercado Pago. Entrega en menos de una semana.',
     '- Distribuidor y representante oficial de James Deakin Gin (London Dry Gin argentino, destilado en Mendoza, medalla de oro).',
     '- Venta de alcohol solo a mayores de 18 años.', '', '## Categorías', '']
for f in F:
    n = sum(1 for p in P if p['f'] == f['f'])
    if n: L.append(f'- {f["name"]} ({n} productos): {f.get("desc","")}')
L += ['', '## Productos destacados', '']
for p in P:
    if p['f'] in ('jd', 'gk', 'combos') or p['id'] == 'tm-rosso' or p.get('pa'):
        L.append(f'- {p["n"]} ({p["b"]}, {p.get("s","")}): {precio(p)}{" (antes " + fm(p["pa"]) + ")" if p.get("pa") else ""} — {BASE}/#p-{p["id"]}')
L += ['', f'Precios vigentes desde el {d.get("v","")}. Actualizado el {hoy}.']
open('llms.txt', 'w', encoding='utf-8').write('\n'.join(L) + '\n')

# sitemap
urls = [('', '1.0'), ('productos.html', '0.8'), ('llms.txt', '0.3')]
open('sitemap.xml', 'w', encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{BASE}/{u}</loc><lastmod>{hoy}</lastmod><priority>{pr}</priority></url>\n' for u, pr in urls) + '</urlset>\n')

# feed para Meta Commerce Manager (catálogo de WhatsApp): Meta pide fotos de 500 px o más
from PIL import Image
os.makedirs('img/meta', exist_ok=True)
def foto_meta(p):
    src = 'img/' + (p.get('dp') or p['i']); dst = f'img/meta/{p["id"]}.jpg'
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        im = Image.open(src).convert('RGB'); s = 600 / max(im.size)
        im = im.resize((round(im.size[0] * s), round(im.size[1] * s)), Image.LANCZOS)
        c = Image.new('RGB', (600, 600), (255, 255, 255)); c.paste(im, ((600 - im.size[0]) // 2, (600 - im.size[1]) // 2))
        c.save(dst, quality=85, optimize=True)
    return f'{BASE}/{dst}'
ALC_FAM = {'jd', 'gk', 'vinos', 'licores', 'cervezas'}
ALC_MARCAS = {'pravda', 'barsol', 'plantation', 'planteray', 'giffard', 'muyu', 'the bitter truth', 'james deakin', 'camaradas'}
def apto_whatsapp(p):
    t = (p['n'] + ' ' + p.get('s', '')).lower()
    return not (p.get('a') or p['f'] in ALC_FAM or p['b'].strip().lower() in ALC_MARCAS or ' alc' in t
                or any(k in t for k in ('vaso', 'copa', 'jarro', 'jarrito', 'coctel', 'cóctel')))
with open('catalogo-meta.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh)
    w.writerow(['id', 'title', 'description', 'availability', 'condition', 'price', 'link', 'image_link', 'brand', 'product_type', 'sale_price'])
    fam = {f['f']: f['name'] for f in F}
    for p in P:
        if p.get('usd'): continue   # los ibéricos se cotizan en dólares por kilo: no van al feed
        if not apto_whatsapp(p): continue   # la política de comercio de WhatsApp prohíbe alcohol y artículos de alcohol
        desc = (p.get('ld') or p.get('d') or p.get('sd') or p.get('s') or p['n']).replace('\n', ' ')[:4900]
        base_price = p.get('pa') or p['p']
        w.writerow([p['id'], f'{p["n"]}'[:150], desc, 'in stock', 'new', f'{base_price} ARS', f'{BASE}/#p-{p["id"]}',
                    foto_meta(p), ('Deli Que Sí' if p.get('inc') else p['b'])[:100], fam.get(p['f'], ''), f'{p["p"]} ARS' if p.get('pa') else ''])
print('ok', len(P), 'productos')
