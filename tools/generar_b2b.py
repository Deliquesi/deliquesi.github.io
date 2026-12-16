#!/usr/bin/env python3
"""Arma comercios-k7m2/data.json (web para comercios) desde b2b_data.json, que genera el motor actualizar_tienda.py.
Uso: python3 tools/generar_b2b.py RUTA/b2b_data.json
Sin costos: solo precio para comercios, PVP sugerido y datos del producto."""
import json, sys, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
d = json.load(open(sys.argv[1], encoding='utf-8'))
fotos = json.load(open('tools/fotos_gins.json', encoding='utf-8'))

# ---- Categorías como la tienda de Goodies (menú desplegable) ----
def categoria(p):
    f, b, n = p['f'], p['b'].lower(), p['n'].lower()
    if f == 'regalos' or p['id'] in ('jd-gorra', 'jd-remera'): return 'Regalería', 'Estuches, vasos y merchandising'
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
    if f == 'gin': return 'Bebidas con alcohol', 'Gins importados'
    if f == 'vinos': return 'Bebidas con alcohol', 'Vinos y champagne'
    if f == 'cervezas': return 'Bebidas con alcohol', 'Cervezas'
    if f == 'licores':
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
out = []
for p in d['products']:
    q = {k: p[k] for k in ('id', 'n', 'b', 's', 'f', 'o', 'mon', 'pb', 'pvp', 'uxb', 'frio', 'alc', 'gin', 'tienda', 't') if k in p}
    q['img'] = fotos.get(p['id']) or p.get('i') or ''
    if q['img'] and not os.path.exists('img/' + q['img']): q['img'] = ''
    if q['pvp']: q['pvp'] = round(q['pvp'], 2 if p['mon'] == 'USD' else 0)
    q['cat'], q['sub'] = categoria(p)
    q['r'] = rubros(p, q['cat'], q['sub'])
    out.append(q)
ids = {q['id']: q for q in out}
combos = []
for c in json.load(open('tools/combos.json', encoding='utf-8')):
    if not all(i in ids for i, _ in c['items']): continue   # si falta un producto, el combo no se muestra
    pb = sum(ids[i]['pb'] * k for i, k in c['items']); pvp = sum((ids[i]['pvp'] or ids[i]['pb']) * k for i, k in c['items'])
    combos.append(dict(id=c['id'], n=c['n'], d=c['d'], items=c['items'], pb=round(pb), pvp=round(pvp), img=c.get('img') or ids[c['items'][0][0]]['img']))
s = json.dumps(dict(v=d['v'], contactos=d['contactos'], min=d['min'], fams=d['fams'], products=out, combos=combos), ensure_ascii=False, separators=(',', ':'))
assert 'cost' not in s
open('comercios-k7m2/data.json', 'w', encoding='utf-8').write(s)
print('ok', len(out), 'productos;', sum(1 for q in out if not q['img']), 'sin foto')
