"""Ilustraciones de la familia de piezas de Deli Que Sí: siluetas con contorno grueso y relleno pálido, más detalles a color."""
import math,re
NAVY,ORO='#0f1933','#a8740d'
def rueda(cx,cy,r,cas,pul,seg,g=0,n=8,pt='#fff'):   # rodaja de cítrico
    s=f'<g transform="translate({cx} {cy}) rotate({g})"><circle r="{r}" fill="{cas}"/><circle r="{r*.88}" fill="{pt}"/>'
    for k in range(n):
        a0,a1=2*math.pi*k/n+.09,2*math.pi*(k+1)/n-.09; R=r*.79; q=r*.13; am=(a0+a1)/2
        x0,y0,x1,y1=R*math.cos(a0),R*math.sin(a0),R*math.cos(a1),R*math.sin(a1)
        s+=f'<path d="M{q*math.cos(am):.1f} {q*math.sin(am):.1f}L{x0:.1f} {y0:.1f}A{R:.1f} {R:.1f} 0 0 1 {x1:.1f} {y1:.1f}Z" fill="{pul}" stroke="{pul}" stroke-width="{r*.05:.1f}" stroke-linejoin="round"/><path d="M{r*.34*math.cos(am):.1f} {r*.34*math.sin(am):.1f}L{r*.62*math.cos(am):.1f} {r*.62*math.sin(am):.1f}" stroke="{seg}" stroke-width="{r*.07:.1f}" stroke-linecap="round"/>'
    return s+'</g>'
lima=lambda cx,cy,r,g=0: rueda(cx,cy,r,'#5f9e1f','#b5dc55','#dff2a0',g)
naranja=lambda cx,cy,r,g=0: rueda(cx,cy,r,'#f07a13','#ffa63c','#ffd08c',g,n=9)
def hielo(x,y,l,g=0,c='#9db8e8',f='#f7fbff'): return f'<g transform="translate({x} {y}) rotate({g})"><rect x="{-l/2}" y="{-l/2}" width="{l}" height="{l}" rx="{l*.2}" fill="{f}" stroke="{c}" stroke-width="5"/><path d="M{-l*.27} {-l*.02}V{-l*.24}H{l*.0}" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/></g>'
def aceituna(x,y,g=0,k=1): return f'<g transform="translate({x} {y}) rotate({g}) scale({k})"><ellipse rx="24" ry="18.500" fill="#8fa83a"/><path d="M-13 -9C-6 -14 5 -14 12 -9" fill="none" stroke="#c4d77a" stroke-width="5" stroke-linecap="round"/><ellipse cx="20" cy="0" rx="6" ry="8" fill="#d9382a"/></g>'
def cubo(x,y,l,g=0): return f'<g transform="translate({x} {y}) rotate({g})"><path d="M{-l*.5} {-l*.25}L0 {-l*.52}L{l*.5} {-l*.25}V{l*.3}L0 {l*.58}L{-l*.5} {l*.3}Z" fill="#ffd34d"/><path d="M{-l*.5} {-l*.25}L0 {l*.02}L{l*.5} {-l*.25}L0 {-l*.52}Z" fill="#ffe68f"/><path d="M0 {l*.02}V{l*.58}L{l*.5} {l*.3}V{-l*.25}Z" fill="#f3b92c"/></g>'
def salame(x,y,r): return f'<g transform="translate({x} {y})"><circle r="{r}" fill="#a52a2a"/><circle r="{r*.88}" fill="#cf4a45"/>'+''.join(f'<circle cx="{r*a:.1f}" cy="{r*b:.1f}" r="{r*c:.1f}" fill="#f6cfc6"/>' for a,b,c in [(-.4,-.3,.13),(.2,-.5,.1),(.45,.05,.14),(-.05,.05,.1),(-.45,.3,.11),(.12,.48,.13),(.5,-.4,.07),(-.15,-.62,.07),(-.62,0,.06)])+'</g>'
def vapor(x,y,h,c,w=6): return f'<path d="M{x} {y}c-{h*.22} -{h*.2} {h*.22} -{h*.36} 0 -{h*.58}s{h*.18} -{h*.3} 0 -{h*.42}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def chispa(x,y,r,c): return f'<path d="M{x} {y-r}Q{x+r*.12} {y-r*.12} {x+r} {y}Q{x+r*.12} {y+r*.12} {x} {y+r}Q{x-r*.12} {y+r*.12} {x-r} {y}Q{x-r*.12} {y-r*.12} {x} {y-r}Z" fill="{c}"/>'
def medialuna(x,y,k=1,g=0,c='#b8661f'):   # personaje propio: medialuna con boina y bigote
    return (f'<g transform="translate({x} {y}) rotate({g}) scale({k})" stroke-linecap="round" stroke-linejoin="round"><path d="M14 112C-4 84 10 40 44 22C68 10 102 10 126 22C160 40 174 84 156 112C150 121 138 118 134 108C126 84 110 74 85 74C60 74 44 84 36 108C32 118 20 121 14 112Z" fill="#ffd894" stroke="{c}" stroke-width="10"/>'
      f'<path d="M47 24C40 40 44 60 55 77M123 24C130 40 126 60 115 77M15 60C27 65 36 76 40 92M155 60C143 65 134 76 130 92" fill="none" stroke="#dc9a45" stroke-width="6"/>'
      f'<circle cx="72" cy="38" r="5" fill="{NAVY}"/><circle cx="98" cy="38" r="5" fill="{NAVY}"/><path d="M65 28Q72 23 78 28M92 25Q99 19 106 25" fill="none" stroke="{NAVY}" stroke-width="4"/>'
      f'<path d="M85 52C78 45 66 47 63 54C60 60 53 58 53 51M85 52C92 45 104 47 107 54C110 60 117 58 117 51" fill="none" stroke="{NAVY}" stroke-width="6.500"/><path d="M78 63Q85 68 92 63" fill="none" stroke="{NAVY}" stroke-width="4"/>'
      f'<path d="M93 -22L98 -34" stroke="#a82417" stroke-width="8"/><path d="M38 15C30 -6 58 -25 92 -23C128 -21 146 -1 133 13C126 20 108 15 87 14C65 13 48 23 38 15Z" fill="#e2452f" stroke="#a82417" stroke-width="8"/></g>')
def svg(s,w=450,h=470,cl='sil'): return f'<svg class="{cl}" viewBox="0 0 {w} {h}">{s}</svg>'
def copa(c='#3d51a4'):
    b='M70 26C22 112 6 214 58 298C98 360 156 382 206 388L206 432C206 450 122 452 104 464H346C328 452 244 450 244 432L244 388C294 382 352 360 392 298C444 214 428 112 380 26Z'
    return svg(f'<defs><clipPath id="cop"><path d="{b}"/></clipPath></defs><path d="{b}" fill="#fff"/><g clip-path="url(#cop)"><path d="M0 74C70 58 130 90 225 74S380 58 450 76V400H0Z" fill="#e9f0ff"/>'
      +''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#a9bdf0" stroke-width="4"/>' for x,y,r in [(66,214,8),(92,268,6),(388,190,7),(372,250,10),(350,300,6),(120,318,8),(400,160,5),(52,176,5)])
      +f'</g><path d="{b}" fill="none" stroke="{c}" stroke-width="11" stroke-linejoin="round"/><path d="M70 26H380" stroke="{c}" stroke-width="11" stroke-linecap="round"/>'
      +lima(386,34,46,12)+chispa(24,54,17,c))
def vaso(c='#e2571e'):
    b='M38 40L72 420Q76 462 118 462H332Q374 462 378 420L412 40Z'
    return svg(f'<defs><clipPath id="vas"><path d="{b}"/></clipPath></defs><path d="{b}" fill="#fff"/><g clip-path="url(#vas)"><path d="M0 84C90 66 150 100 225 84S380 68 450 86V424H0Z" fill="#ffe4d3"/><path d="M0 424H450V470H0Z" fill="#fff6f0"/></g>{hielo(98,232,74,-14,"#f0a27c","#fff7f2")}{hielo(350,244,70,16,"#f0a27c","#fff7f2")}{hielo(362,330,60,-8,"#f0a27c","#fff7f2")}{hielo(104,322,62,10,"#f0a27c","#fff7f2")}<path d="{b}" fill="none" stroke="{c}" stroke-width="11" stroke-linejoin="round"/>'
      +naranja(60,48,54,-10)+chispa(430,170,15,c)+chispa(20,300,12,'#f07a13'))
def tabla(c='#b07a2c'):
    b='M22 126Q22 82 66 82H150Q178 82 178 56V52A47 47 0 0 1 272 52V56Q272 82 300 82H384Q428 82 428 126V420Q428 464 384 464H66Q22 464 22 420Z'
    return svg(f'<defs><clipPath id="tab"><path d="{b}"/></clipPath></defs><path d="{b}" fill="#fdf4e2"/><g clip-path="url(#tab)" fill="none" stroke="#f0dcb6" stroke-width="5"><path d="M56 70C70 190 40 300 60 470M398 70C384 200 412 330 392 470M196 0C204 40 192 60 200 96M252 0C246 34 260 60 250 96M80 400C160 420 240 396 390 414"/></g><path d="{b}" fill="none" stroke="{c}" stroke-width="11"/><circle cx="225" cy="50" r="17" fill="#fff" stroke="{c}" stroke-width="9"/>'+chispa(414,44,16,c)+chispa(384,18,9,'#8fa83a'))
def chopp(c='#d8920c'):
    b='M52 110H352V412Q352 462 302 462H102Q52 462 52 412Z'
    f=re.sub(r'(-?\d+) (-?\d+)',lambda m:f'{m.group(1)} {int(m.group(2))*1.2-9:.0f}','M40 122C10 118 8 66 50 62C54 20 118 6 142 36C164 2 232 4 248 38C276 14 330 26 332 64C384 60 392 118 356 124C350 128 348 146 336 146S322 128 312 128C300 128 304 176 286 176S272 132 258 130C240 128 200 134 176 130C158 130 160 160 146 160S136 130 122 128C100 126 58 130 40 122Z')   # espuma alta: entran dos renglones
    return svg(f'<path d="M352 176H388Q440 176 440 230V320Q440 376 388 376H352" fill="none" stroke="{c}" stroke-width="11"/><path d="M352 212H380Q404 212 404 238V314Q404 340 380 340H352" fill="none" stroke="{c}" stroke-width="11"/><path d="{b}" fill="#ffeeb8"/><path d="M96 190V420M308 190V420" stroke="#fbd873" stroke-width="16" stroke-linecap="round"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".9"/>' for x,y,r in [(76,250,6),(82,330,8),(332,300,5),(326,380,8)])
      +f'<path d="{b}" fill="none" stroke="{c}" stroke-width="11"/><path d="{f}" fill="#fff" stroke="{c}" stroke-width="11" stroke-linejoin="round"/>'+chispa(16,220,12,c))
def taza(c='#b5385c'):
    b='M30 112H352V330Q352 440 242 440H140Q30 440 30 330Z'
    return svg(f'{vapor(66,94,74,"#e7a9ba")}{vapor(140,94,88,"#e7a9ba")}{medialuna(206,37,.77,4)}<path d="M352 160H384Q442 160 442 226T384 300H350" fill="none" stroke="{c}" stroke-width="11"/><path d="M352 194H380Q408 194 408 228T380 264H352" fill="none" stroke="{c}" stroke-width="11"/><path d="{b}" fill="#fdeef2" stroke="{c}" stroke-width="11" stroke-linejoin="round"/><path d="M12 446H372Q360 466 330 466H54Q24 466 12 446Z" fill="#fff" stroke="{c}" stroke-width="10" stroke-linejoin="round"/>'+chispa(384,50,10,'#f0a51d')+chispa(414,94,14,'#f0a51d'))
def burger(c='#b8661f'):
    top='M26 176C26 62 122 14 225 14S424 62 424 176Q424 188 410 188H40Q26 188 26 176Z'
    ses=''.join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5.500" transform="rotate({g} {x} {y})" fill="#fff" stroke="#e6b877" stroke-width="2.500"/>' for x,y,g in [(108,66,-30),(160,40,-14),(226,34,4),(290,42,18),(344,68,32),(196,58,-20),(262,60,24)])
    lec='M14 206C22 184 44 196 60 206S98 224 116 208S156 190 176 206S214 226 236 208S276 190 296 206S336 226 356 208S398 188 418 202S444 222 432 232C420 244 396 236 380 232H66C50 236 30 246 18 236C8 228 8 216 14 206Z'
    qu='M22 232H428L388 262L352 236L300 284L252 236L196 268L150 236L104 276L62 236Z'
    return svg(f'<path d="{top}" fill="#ffe2b4" stroke="{c}" stroke-width="11" stroke-linejoin="round"/>{ses}<path d="{qu}" fill="#ffc72e" stroke="#e39a0a" stroke-width="5" stroke-linejoin="round"/><path d="{lec}" fill="#8cc63f" stroke="#5d9626" stroke-width="6" stroke-linejoin="round"/><path d="M36 386C36 372 50 366 64 372S100 386 118 374S160 366 180 376S222 386 244 374S288 366 308 376S350 386 370 374S414 366 414 386V396H36Z" fill="#e2452f" stroke="#b22a1c" stroke-width="5" stroke-linejoin="round"/><path d="M28 396H422V410Q422 464 368 464H82Q28 464 28 410Z" fill="#ffe2b4" stroke="{c}" stroke-width="11" stroke-linejoin="round"/>'+chispa(22,44,17,'#e2452f')+chispa(432,34,16,'#f0a51d')+chispa(62,12,10,'#f0a51d')+chispa(4,104,10,'#5d9626')+chispa(446,100,11,'#e2452f'))
