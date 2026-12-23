#!/usr/bin/env python3
"""El flyer de combos es uno solo (fondo blanco) y se arma en tools/piezas/flyer_combos.py. Este archivo queda para que el comando de siempre siga andando.
Uso: python3 tools/catalogo/hacer_flyer_combos.py [carpeta_de_salida]"""
import os,runpy,sys
P=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','piezas')); sys.path.insert(0,P)
runpy.run_path(os.path.join(P,'flyer_combos.py'),run_name='__main__')
