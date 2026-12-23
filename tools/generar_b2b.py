#!/usr/bin/env python3
"""Arma comercios-k7m2/data.json (web para comercios) desde b2b_data.json, que genera el motor actualizar_tienda.py.
Uso: python3 tools/generar_b2b.py RUTA/b2b_data.json
Sin costos ni combos (van solo en la tienda): precio para comercios, PVP sugerido, marca con logo y rubros.
Correrlo después de copiar data/catalogo.json: de ahí toma la descripción de cada marca."""
import json, sys, os, re, unicodedata
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
d = json.load(open(sys.argv[1], encoding='utf-8'))
fotos = json.load(open('tools/fotos_gins.json', encoding='utf-8'))
nombres = json.load(open('tools/nombres_gins.json', encoding='utf-8'))   # la lista de Goodies trae los gins en minúscula
logos = json.load(open('data/marcas.json', encoding='utf-8'))
tienda = json.load(open('data/catalogo.json', encoding='utf-8'))

# ---- Categorías como la tienda de Goodies (menú desplegable) ----
def categoria(p):
    f, b, n = p['f'], p['b'].lower(), p['n'].lower()
    if f == 'regalos' or p['id'] in ('jd-gorra', 'jd-remera') or n.startswith('copa '): return 'Regalería', 'Estuches, vasos y merchandising'
    if f == 'almacen':
        if 'aceite' in n or 'vinagre' in n: return 'Almacén', 'Aceites y vinagres'
        if b in ('badia', 'the gourmet collection'): return 'Almacén', 'Especias'
        if b == 'bonalma': return 'Almacén', 'Pastas y sémola'
        if b == "campbell's": return 'Almacén', 'Sopas y conservas'
        return 'Almacén', 'Salsas y aderezos'
    if f == 'snacks':
        if b in ('snack factory', "snyder's of hanover", 'tiyapuy'): return 'Almacén', 'Snacks'
        if b == 'herr kukumber': return 'Almacén', 'Sopas y conservas'
        if b == 'montellano': return 'Almacén', 'Fiambres ibéricos'
        if b == 'kyros': return 'Almacén', 'Hummus'
        return 'Almacén', 'Quesos'
    if f == 'chocolates':
        return ('Almacén', 'Galletitas') if b == 'la mère poulard' else ('Almacén', 'Chocolates')
    if f == 'mermeladas':
        if b.startswith('segafredo'): return 'Almacén', 'Café'
        if 'chutney' in n: return 'Almacén', 'Chutneys'
        return 'Almacén', 'Mermeladas y dulces'
    if f == 'aguas':
        if 'perrier' in b: return 'Bebidas sin alcohol', 'Aguas Perrier'
        if b == 'bragg': return 'Bebidas sin alcohol', 'Refrescos'
        return 'Bebidas sin alcohol', 'Jugos'
    if f == 'barra':
        if b == 'the bitter truth': return 'Bebidas con alcohol', 'Bitters'
        if b == 'giffard': return 'Bebidas sin alcohol', 'Jarabes para coctelería'
        return 'Bebidas sin alcohol', 'Tónicas y mixers'
    if f == 'jd': return 'Bebidas con alcohol', 'James Deakin y Camaradas'
    if f == 'gk': return 'Bebidas con alcohol', 'Hidromiel'
    if f == 'gin' and b != 'mg spirit': return 'Bebidas con alcohol', 'Gins importados'
    if f == 'vinos': return 'Bebidas con alcohol', 'Vinos y champagne'
    if f == 'cervezas': return 'Bebidas con alcohol', 'Cervezas'
    if f in ('licores', 'gin'):
        if 'vermouth' in n or 'vermut' in n: return 'Bebidas con alcohol', 'Vermut'
        if 'vodka' in n or b == 'pravda' or (b == 'mg spirit'): return 'Bebidas con alcohol', 'Vodkas y premezclas'
        if b == 'barsol': return 'Bebidas con alcohol', 'Piscos'
        if b == 'planteray': return 'Bebidas con alcohol', 'Rones'
        return 'Bebidas con alcohol', 'Licores'
    return 'Almacén', 'Otros'

# ---- Qué ofrecerle a cada rubro (pedido de Kevin, 16/12) ----
def rubros(p, cat, sub):
    b, n, f = p['b'].lower(), p['n'].lower(), p['f']
    sin_alc = cat == 'Bebidas sin alcohol'
    jam = sub == 'Mermeladas y dulces'
    ader = sub == 'Salsas y aderezos'
    oliva = 'aceite de oliva' in n
    snk = f == 'snacks'
    perrier = 'perrier' in b
    r = {'almacen', 'super'}
    if not (jam or b == 'bonalma'): r.add('vinoteca')
    if jam or sub == 'Chutneys' or snk or b == "campbell's" or ader or sin_alc or cat == 'Regalería' or b in ('snowdonia', 'caprice') or sub in ('Quesos', 'Café') \
       or b in ('st. dalfour', 'mackays', 'la mère poulard', "q'uma", 'perrier'):
        r.add('panaderia')
    if jam or sub == 'Café' or sub == 'Jugos' or perrier or b in ('v8', 'britvic', 'la mère poulard', 'kansas', "monk's café", 'caprice', 'segafredo zanetti',
                                                              'st. dalfour', 'snowdonia', "campbell's", 'bragg'):
        r.add('cafeteria')
    if jam or b in ("campbell's", 'herr kukumber', 'snowdonia', 'caprice', 'bonalma', "d'aguirre", 'vistalba', 'badia', 'kyros', 'bragg', 'fruggina', 'st. dalfour') \
       or (snk and b != 'montellano') or sin_alc or ader or oliva or sub == 'Chocolates':
        r.add('dietetica')
    if b in ("campbell's", 'la mère poulard', 'snowdonia', 'kyros', 'herr kukumber', "q'uma", 'v8', 'britvic', "snyder's of hanover", 'snack factory') or sin_alc \
       or perrier or (snk and b != 'montellano') or ader or sub == 'Cervezas' or 'champagne' in n or sub == 'Chocolates':
        r.add('kiosco')
    if cat == 'Bebidas con alcohol' or sub == 'Cervezas' or sub == 'Bitters' or b in ('kansas', 'snowdonia', 'montellano', 'britvic', 'giffard', 'perrier', 'james deakin') \
       or ader or 'balde' in n or 'salsa' in n:
        r.add('bar')
    if jam or sub in ('Chocolates', 'Galletitas') or b in ("campbell's", 'caprice', 'perrier', "snyder's of hanover", 'snack factory', "q'uma", 'la mère poulard', 'st. dalfour') \
       or snk or ader or oliva or cat in ('Bebidas sin alcohol', 'Bebidas con alcohol', 'Regalería'):
        r.add('hotel')
    if p['id'] == 'jd-bubbles': r |= {'vinoteca', 'almacen', 'panaderia', 'cafeteria', 'dietetica', 'kiosco', 'bar', 'hotel', 'super'}
    return sorted(r)
# ---- Muro de marcas: mismo orden y rubros que el flyer para comercios ----
MURO = [
 ('Argentinas de autor', ['James Deakin', 'Camaradas', 'Testa Matta', 'Tierras Altas', 'Golden Kragë', 'Vistalba', 'Crown']),
 ('Quesos y picada', ['García Baquero', 'Montellano', 'Philadelphia', 'Babybel', 'La Vaca que Ríe', 'Briette', 'Chateau Chantal', 'Snowdonia', 'Kyros', 'Herr Kukumber', "Snyder's of Hanover", 'Snack Factory', 'Tiyapuy']),
 ('Almacén gourmet', ['Maille', 'Bornibus', "Campbell's", 'Prego', 'Kansas', "French's", 'Cholula', 'Badia', 'The Gourmet Collection', 'Bonalma', "D'Aguirre"]),
 ('Dulces y café', ['St. Dalfour', 'Mackays', 'La Mère Poulard', 'Caprice', "Q'uma", 'Segafredo Zanetti']),
 ('Sin alcohol', ['Perrier', 'Maison Perrier', 'V8', 'Fruggina', 'Bragg', 'Britvic']),
 ('Barra y destilados', ['Giffard', 'The Bitter Truth', 'Muyu', 'Pravda', 'Barsol', 'Planteray', 'Acqua Bianca', 'Dutch Cacao', 'MG Spirit', 'G. Richomme']),
 ('Cervezas del mundo', ['Erdinger', 'Weidmann', 'Gulden Draak', 'Piraat', "Monk's Café", 'Baptist', 'Bornem', 'La Dix', 'Monastère', 'Martens', 'Oranjeboom', 'X-Mark', 'Cusqueña', 'Pilsen Callao']),
 ('Gins importados', ['Mermaid', 'Rock Rose', "G'Vine", 'Maison Ferrand', 'Puerto De Indias', 'Yu Gin', 'Knut Hansen', 'Ashmont']),
]
def slug(b):
    if b in logos: return logos[b]['l']
    t = unicodedata.normalize('NFD', b).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')

out = []; grupo = {}
for p in d['products']:
    if p['id'] in nombres: p['n'], p['s'] = nombres[p['id']]
    q = {k: p[k] for k in ('id', 'n', 'b', 's', 'o', 'mon', 'pb', 'pvp', 'uxb', 'frio', 'tienda', 't') if p.get(k)}
    q['pvp'] = round(p['pvp'], 2 if p['mon'] == 'USD' else 0) if p['pvp'] else None
    img = fotos.get(p['id']) or p.get('i') or ''
    if img and os.path.exists('img/' + img): q['img'] = img
    cat, sub = categoria(p); q['r'] = rubros(p, cat, sub)
    q['cat'], q['grp'] = ('Bebidas', cat[8:].capitalize()) if cat.startswith('Bebidas') else (cat, '')
    q['sub'] = sub
    grupo.setdefault(p['b'], p['g']); out.append(q)
en_muro = [b for _, L in MURO for b in L]; hay = {q['b'] for q in out}
if hay - set(en_muro): print('AVISO, marcas sin lugar en el muro (van al final):', sorted(hay - set(en_muro)))
if hay - set(logos): print('marcas sin logo (salen con el nombre escrito):', sorted(hay - set(logos)))
muro = [(g, [b for b in L if b in hay]) for g, L in MURO] + ([('Más marcas', sorted(hay - set(en_muro)))] if hay - set(en_muro) else [])
marcas = [dict(b=b, k=slug(b), g=g, n=sum(q['b'] == b for q in out), d=tienda['brands'].get(grupo[b]) or tienda['brands'].get(b) or '',
               **({'l': logos[b]['l'] + '.webp'} if b in logos else {}), **({'bg': logos[b]['bg']} if logos.get(b, {}).get('bg') else {})) for g, L in muro for b in L]
s = json.dumps(dict(v=d['v'], contactos=d['contactos'], min=d['min'], brands=marcas, products=out), ensure_ascii=False, separators=(',', ':'))
assert 'cost' not in s
open('comercios-k7m2/data.json', 'w', encoding='utf-8').write(s)
print('ok', len(out), 'productos;', len(marcas), 'marcas;', [q['id'] for q in out if not q.get('img')], 'sin foto;', len(s) // 1024, 'KB')
