#!/usr/bin/env python3
"""Flyer A5 de combos, versión azul para mandar por celular, en PDF y PNG. El de fondo blanco para imprimir sale de tools/piezas/flyer_combos.py.
Uso: python3 tools/catalogo/hacer_flyer_combos.py [carpeta_de_salida]
Lee data/catalogo.json: correrlo después de actualizar la tienda. SEL = los 8 combos que salen; CORTO = la línea de cada uno."""
import json,html,re,os,sys,tempfile
from PIL import Image
import numpy as np
from playwright.sync_api import sync_playwright
K=os.path.dirname(os.path.abspath(__file__))+'/'; R=os.path.abspath(K+'../..')+'/'; T=tempfile.mkdtemp()+'/'; O=(sys.argv[1] if len(sys.argv)>1 else '.').rstrip('/')+'/'; os.makedirs(O,exist_ok=True)
D=json.load(open(R+'data/catalogo.json',encoding='utf-8')); C={p['id']:p for p in D['products'] if p['f']=='combos'}; esc=html.escape
fm=lambda n:'$&nbsp;'+f'{round(n):,}'.replace(',','.')
SEL=['cb-gintonic','cb-negroni','cb-picada','cb-vermut','cb-cervezas','cb-desayuno','cb-pastas','cb-hamburguesas']
CORTO={'cb-picada':'Queso ibérico García Baquero, Pretzel Crisps y Malbec Estate','cb-vermut':'Vermut Testa Matta, Perrier 750 ml y papas nativas Tiyapuy','cb-cervezas':"Erdinger Dunkel, Cusqueña Negra y pretzels Snyder's de cheddar",'cb-desayuno':'3 mermeladas St. Dalfour con cuchara y galletas La Mère Poulard','cb-pastas':'Spaghetti Bonalma, salsa Prego y Malbec Estate','cb-hamburguesas':'Ketchup y barbacoa Kansas, mostaza Dijon Maille','cb-gintonic':'James Deakin London Dry Gin y 4 tónicas Britvic','cb-negroni':'James Deakin London Dry Gin y vermut Testa Matta'}
cards=''
for i in [x for x in SEL if x in C]:   # si a un combo le falta stock, no sale
    p=C[i]; im=Image.open(R+'img/'+p['i']).convert('RGB'); lo=np.array(im).min(axis=2); ys,xs=np.where(lo<236); im.crop((max(0,xs.min()-8),max(0,ys.min()-8),xs.max()+8,ys.max()+12)).save(f'{T}f_{i}.png')
    off=round((1-p['p']/p['pa'])*100)
    cards+=f'<div class="card"><div class="im"><img src="{T}f_{i}.png"></div><div class="tx"><div class="nm">{esc(p["n"])}</div><div class="li">{esc(CORTO[i])}</div><div class="pr"><span class="was">{fm(p["pa"])}</span><span class="off">{off}% OFF</span><span class="now">{fm(p["p"])}</span></div></div></div>'
css=open(K+'flyer_combos.css',encoding='utf-8').read().replace('@@F@@',K+'fuentes/')
body=f'''<div class="page" id="p"><div class="frame"></div><div class="k">Combos y experiencias</div><h1>Deli <b>Que Sí</b></h1><div class="badge"><img src="{R}img/jd_label.jpg"></div>
<h2>Dos o tres que van juntos.</h2><h3>Elegís el combo y te lo llevamos a tu casa.</h3><div class="grid">{cards}</div>
<div class="foot"><img src="{K}qr_tienda.svg"><div><div class="t">Escaneá y <span>pedí el tuyo</span></div><div class="d">{len(C)} combos y más de 260 productos en deliquesi.github.io<br>Envío sin cargo a CABA y GBA · Pedido mínimo desde $&nbsp;40.000</div><div class="w">WhatsApp 11 5625-3726</div></div></div>
<div class="legal">Beber con moderación. Prohibida la venta de bebidas alcohólicas a menores de 18 años. Precios sujetos a stock, vigentes desde el {D['v']}.</div></div><script>if(location.hash==='#light'){{document.getElementById('p').classList.add('light');const i=document.querySelector('.badge img');i.src='{K}logos/james-deakin-calado.png';i.style.objectFit='contain'}}</script>'''
open(T+'combos.html','w',encoding='utf-8').write(f'<!DOCTYPE html><html lang="es-AR"><head><meta charset="utf-8"><title>Combos Deli Que Sí</title><style>{css}</style></head><body>{body}</body></html>')
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1748,'height':2480})
    for n,h in (('Flyer_Combos_DeliQueSi',''),):
        g.goto('file://'+T+'combos.html'+h); g.reload(); g.wait_for_timeout(900); print(g.evaluate("[document.querySelector('.foot').getBoundingClientRect().bottom,document.querySelector('.legal').getBoundingClientRect().top,...[...document.querySelectorAll('.tx')].map(t=>t.scrollHeight-t.clientHeight)]"))
        g.screenshot(path=O+n+'.png'); g.pdf(path=O+n+'.pdf',width='148mm',height='210mm',print_background=True,scale=148/(1748/96*25.4))
    b.close()
print('listo',O)
