"""Stickers de 57 x 57 mm: 15 por hoja A4 (3 columnas x 5 filas), 5 diseños. Cortes rectos, comparten línea.
El dibujo se arma a 58 mm y la hoja entera se achica a 57: así quedan 6 mm blancos arriba y abajo y ninguna impresora corta el borde.
Uso: python3 tools/piezas/stickers6.py [carpeta_de_salida]"""
import json,html,os,re,sys,tempfile
from piezas import *
from playwright.sync_api import sync_playwright
K=os.path.dirname(os.path.abspath(__file__))+'/'; R=os.path.abspath(K+'../..')+'/'; F=R+'tools/catalogo/fuentes/'; T=tempfile.mkdtemp()+'/'; O=(sys.argv[1] if len(sys.argv)>1 else '.').rstrip('/')+'/'; os.makedirs(O,exist_ok=True); CP=K+'p/'; L=58
qr=open(R+'tools/catalogo/qr_tienda.svg',encoding='utf-8').read(); qr=qr[qr.index('<svg'):]; m=re.search(r'width="([\d.]+)[^"]*" height="([\d.]+)"',qr)
if 'viewBox' not in qr: qr=qr.replace(m.group(0),f'viewBox="0 0 {m.group(1)} {m.group(2)}"',1)
S=lambda s: f'<svg class="s" viewBox="0 0 580 580">{s}</svg>'
def tabla(c='#b07a2c'):
    b='M28 134Q28 84 78 84H216Q240 84 240 60V58A50 50 0 0 1 340 58V60Q340 84 364 84H502Q552 84 552 134V502Q552 552 502 552H78Q28 552 28 502Z'
    return S(f'<defs><clipPath id="t6"><path d="{b}"/></clipPath></defs><path d="{b}" fill="#fdf4e2"/><g clip-path="url(#t6)" fill="none" stroke="#f0dcb6" stroke-width="5"><path d="M58 80C74 200 42 380 64 580M522 80C504 200 540 400 516 580M20 540C200 528 400 550 560 534"/></g><path d="{b}" fill="none" stroke="{c}" stroke-width="13"/><circle cx="290" cy="56" r="18" fill="#fff" stroke="{c}" stroke-width="10"/>')
def queso(c='#e9b32b'):
    b='M28 78Q28 28 78 28H502Q552 28 552 78V502Q552 552 502 552H78Q28 552 28 502Z'; B=[(552,238,21),(28,250,20),(418,28,24),(288,552,24)]
    return S(f'<defs><clipPath id="q6"><path d="{b}"/></clipPath></defs><path d="{b}" fill="#fff6d8" stroke="{c}" stroke-width="13"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r+1}" fill="#fff"/><g clip-path="url(#q6)"><circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="24"/><circle cx="{x}" cy="{y}" r="{r-3}" fill="#fff"/></g>' for x,y,r in B)+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffeaa8" stroke="#f0c95a" stroke-width="5"/>' for x,y,r in [(516,64,11),(64,64,9),(300,266,13),(64,522,10),(522,528,8)]))
def galleta(c='#c9483b'):
    n=9; a,b=40,540; p=(b-a)/n; d=f'M{a} {a}'
    for k in range(n): d+=f'A{p/2} {p/2} 0 0 1 {a+p*(k+1):.1f} {a}'
    for k in range(n): d+=f'A{p/2} {p/2} 0 0 1 {b} {a+p*(k+1):.1f}'
    for k in range(n): d+=f'A{p/2} {p/2} 0 0 1 {b-p*(k+1):.1f} {b}'
    for k in range(n): d+=f'A{p/2} {p/2} 0 0 1 {a} {b-p*(k+1):.1f}'
    return S(f'<path d="{d}Z" fill="#fff4ea" stroke="{c}" stroke-width="12" stroke-linejoin="round"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="4.500" fill="#efc3a4"/>' for x,y in [(60,62),(60,518),(520,62),(520,518)]))
def olla(c='#2f7d58'):
    return S(f'<g fill="none" stroke="{c}" stroke-width="12" stroke-linejoin="round"><path d="M58 236H42Q12 236 12 266V316Q12 346 42 346H58M522 236H538Q568 236 568 266V316Q568 346 538 346H522" fill="#fff"/><path d="M58 172H522V500Q522 560 462 560H118Q58 560 58 500Z" fill="#f1faf4"/><path d="M62 152Q70 42 290 36Q510 42 518 152Z" fill="#dff1e6"/><path d="M262 38Q250 9 290 9T318 38Z" fill="#fff"/><path d="M52 150H528Q542 150 542 164T528 178H52Q38 178 38 164T52 150Z" fill="#fff"/></g>')
def bolsa(c='#3d51a4'):
    z='M44 96'+''.join(f'L{44+k*20.5+10.25:.1f} 112L{44+(k+1)*20.5:.1f} 96' for k in range(24))
    return S(f'<path d="M196 104C190 20 236 12 290 12S390 20 384 104" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round"/><path d="{z}V524Q536 556 504 556H76Q44 556 44 524Z" fill="#edf1fd" stroke="{c}" stroke-width="12" stroke-linejoin="round"/>')
def fotos(L): return ''.join(f'<img src="{CP}{i}.png" style="left:{x}mm;height:{h}mm;transform:rotate({r}deg);z-index:{z}">' for i,x,h,r,z in L)
def st(sil,q,qs,qt,at,asz,ft,ac,yb=52.2,extra='',xo=0):
    return f'''<div class="st">{sil}<div class="q" style="top:{qt}mm;font-size:{qs}mm">{q}</div><div class="a" style="top:{at}mm;font-size:{asz}mm">Deli <em>Que Sí.</em><svg viewBox="0 0 200 16" style="color:{ac}"><path d="M3 11C40 3 92 2 130 6s50 4 67-2" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg></div>
<div class="f" style="bottom:{58-yb+3.1}mm;left:{4.6+xo}mm">{ft}</div>{extra}<div class="r" style="bottom:{58-yb+3.4}mm;right:{5+xo}mm">{qr}</div><div class="t" style="bottom:{58-yb}mm;right:{5+xo}mm;width:20mm">Escaneá y pedilo</div><div class="e" style="bottom:{58-yb}mm;left:{4.6+xo}mm;width:27mm">Envío sin cargo</div></div>'''
D=[st(tabla(),'¿Sale picada?',6.7,10.2,17.2,8.3,fotos([('1Snacks0092',1,20.2,-3,2),('2Q10234',9.4,12,3,4),('1ENCURT0003',18.2,14.2,3,3)]),'#b07a2c',yb=52.6),
   st(queso(),'¿Más queso?',7.4,5.6,13.2,8.7,fotos([('2Q10178',.2,17.4,-4,1),('2Q10003',9.7,17.4,3,2),('2Q10262',13.4,11.4,0,5),('2Q10029',.8,8,0,4)]),'#c99412',yb=51.4),
   st(galleta(),'¿Algo rico<br>con el café?',4.75,6,15.6,7.4,fotos([('1DYM0009',.4,18.6,-4,2),('1GYC0001',12.6,17,2,1),('1DYM0326',4.4,7.6,0,4)]),'#c9483b',yb=50.8,xo=.6),
   st(olla(),'¿Hoy cocinás vos?',4.25,8.5,18.6,7.5,fotos([('1SYP0090',0,18.6,-3,1),('1ADE0442',9,17.6,2,3),('1ADE0440',17.8,18.6,4,2)]),'#2f7d58',yb=53,xo=2.3),
   st(bolsa(),'¿Te das un gusto?',5.35,12.4,18,8,fotos([('1Snacks0109',.8,18,-3,2),('3S-ALC0196',10.8,20,1,1),('1GYC0001',14,15.6,2,3)]),'#e03a2a',yb=52.8,xo=.9)]
css=f'''@font-face{{font-family:Abril;src:url({F}abril-fatface-latin-400-normal.woff2)}}@font-face{{font-family:Hanken;font-weight:800;src:url({F}hanken-grotesk-latin-800-normal.woff2)}}
@page{{size:A4;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}body{{width:210mm;height:297mm;position:relative;background:#fff;color:{NAVY};font-family:Hanken;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.g{{position:absolute;left:18mm;top:3.5mm;display:grid;grid-template-columns:repeat(3,58mm);grid-auto-rows:58mm}}.st{{position:relative;width:58mm;height:58mm}}.s{{position:absolute;inset:0;width:58mm;height:58mm;overflow:visible}}
.q,.a{{position:absolute;left:0;right:0;text-align:center;font-family:Abril;white-space:nowrap;line-height:1}}.a em{{font-style:normal;color:{ORO}}}.a svg{{position:absolute;right:17%;bottom:-1.5mm;width:36%;height:1.9mm}}
.f{{position:absolute;width:26mm;height:22mm}}.f img{{position:absolute;bottom:0;transform-origin:50% 100%}}.r{{position:absolute;width:20mm;height:20mm;background:#fff;border-radius:1.3mm;padding:.9mm;z-index:6}}.r svg{{display:block;width:100%;height:100%}}
.t{{position:absolute;text-align:center;font:800 2.5mm/1 Hanken;white-space:nowrap}}.e{{position:absolute;text-align:center;font:800 2.5mm/1 Hanken;white-space:nowrap}}
.c{{position:absolute;background:#c9ccd6}}.hoja{{position:absolute;inset:0;transform:scale({57/58:.5f});transform-origin:50% 50%}}'''
xs=[18+58*k for k in range(4)]; ys=[3.5+58*k for k in range(6)]   # marcas de corte en los márgenes
marcas=''.join(f'<div class="c" style="left:{x-.1}mm;top:0;width:.2mm;height:3.1mm"></div><div class="c" style="left:{x-.1}mm;bottom:0;width:.2mm;height:3.1mm"></div>' for x in xs)+''.join(f'<div class="c" style="top:{y-.1}mm;left:7mm;width:9mm;height:.2mm"></div><div class="c" style="top:{y-.1}mm;right:7mm;width:9mm;height:.2mm"></div>' for y in ys)
import itertools
orden=[D[(f+c)%5] for f in range(5) for c in range(3)]
def uid(h,k): return re.sub(r'(id="|url\(#)([tq]6)',lambda m:f'{m.group(1)}{m.group(2)}_{k}',h)   # los clipPath no se repiten entre stickers
open(T+'s.html','w',encoding='utf-8').write(f'<!DOCTYPE html><html lang="es-AR"><meta charset="utf-8"><title>Stickers 6x6 Deli Que Sí</title><style>{css}</style><body><div class="hoja"><div class="g">'+''.join(uid(h,k) for k,h in enumerate(orden))+f'</div>{marcas}</div></body></html>')
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(); g=b.new_page(viewport={'width':794,'height':1123},device_scale_factor=3); g.goto('file://'+T+'s.html'); g.wait_for_timeout(1200); print('rotas',g.evaluate("[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)"))
        g.screenshot(path=O+'Stickers_6x6_DeliQueSi_A4.png'); g.pdf(path=O+'Stickers_6x6_DeliQueSi_A4.pdf',format='A4',print_background=True); b.close()
