#!/usr/bin/env python3
"""Arma comercios-k7m2/data.json (web para comercios) desde b2b_data.json, que genera el motor actualizar_tienda.py.
Uso: python3 tools/generar_b2b.py RUTA/b2b_data.json
Sin costos: solo precio para comercios, PVP sugerido y datos del producto."""
import json, sys, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
d = json.load(open(sys.argv[1], encoding='utf-8'))
fotos = json.load(open('tools/fotos_gins.json', encoding='utf-8'))
out = []
for p in d['products']:
    q = {k: p[k] for k in ('id', 'n', 'b', 's', 'f', 'o', 'mon', 'pb', 'pvp', 'uxb', 'frio', 'alc', 'gin', 'tienda', 't') if k in p}
    q['img'] = fotos.get(p['id']) or p.get('i') or ''
    if q['img'] and not os.path.exists('img/' + q['img']): q['img'] = ''
    if q['pvp']: q['pvp'] = round(q['pvp'], 2 if p['mon'] == 'USD' else 0)
    out.append(q)
s = json.dumps(dict(v=d['v'], contactos=d['contactos'], min=d['min'], fams=d['fams'], products=out), ensure_ascii=False, separators=(',', ':'))
assert 'cost' not in s
open('comercios-k7m2/data.json', 'w', encoding='utf-8').write(s)
print('ok', len(out), 'productos;', sum(1 for q in out if not q['img']), 'sin foto')
