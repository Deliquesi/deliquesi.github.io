"""Pone dos flyers A5 en una hoja A4 apaisada, con marca de corte al medio."""
import sys,pymupdf as f
a,b=sys.argv[1:3]; s=f.open(a); d=f.open(); A4=(841.89,595.28); p=d.new_page(width=A4[0],height=A4[1])
for k in (0,1): p.show_pdf_page(f.Rect(k*A4[0]/2,0,(k+1)*A4[0]/2,A4[1]),s,0)
for y0,y1 in ((0,9),(A4[1]-9,A4[1])): p.draw_line((A4[0]/2,y0),(A4[0]/2,y1),color=(.7,.7,.75),width=.4)
d.save(b,garbage=4,deflate=True); print(b,len(d),d[0].rect)
