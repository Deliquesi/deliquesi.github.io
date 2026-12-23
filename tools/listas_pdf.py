#!/usr/bin/env python3
"""Pasa las listas B2B de Excel a PDF para mandar por WhatsApp: A4 apaisado, números con formato argentino
y sin las columnas Cantidad y Subtotal (esas quedan solo en el Excel).
Uso: python3 tools/listas_pdf.py CARPETA_CON_LAS_LISTAS   (necesita LibreOffice y openpyxl)"""
import glob, os, subprocess, sys, tempfile
from openpyxl import load_workbook
d = sys.argv[1]; t = tempfile.mkdtemp(); os.makedirs(t + '/perfil/user')
open(t + '/perfil/user/registrymodifications.xcu', 'w', encoding='utf-8').write('''<?xml version="1.0" encoding="UTF-8"?>
<oor:items xmlns:oor="http://openoffice.org/2001/registry" xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
<item oor:path="/org.openoffice.Setup/L10N"><prop oor:name="ooSetupSystemLocale" oor:op="fuse"><value>es-AR</value></prop></item></oor:items>''')
for f in sorted(glob.glob(os.path.join(d, 'Lista_B2B_*.xlsx'))):
    wb = load_workbook(f); w = wb.active
    for r in range(1, 9):   # la leyenda y el total solo tienen sentido en el Excel
        for c in w[r]:
            if isinstance(c.value, str) and (c.value.startswith('Cargá las cantidades') or c.value == 'Total del pedido'):
                c.value = None
                if c.column > 1:
                    for x in w[r][c.column:]: x.value = None
        for c in w[r]:
            if c.value in ('Cantidad', 'Subtotal'): w.column_dimensions[c.column_letter].hidden = True
    w.page_setup.paperSize = 9; w.page_margins.left = w.page_margins.right = 0.35; w.page_margins.top = w.page_margins.bottom = 0.45
    g = os.path.join(t, os.path.basename(f)); wb.save(g)
    subprocess.run(['soffice', f'-env:UserInstallation=file://{t}/perfil', '--headless', '--convert-to', 'pdf', '--outdir', d, g], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=240)
    print(os.path.splitext(f)[0] + '.pdf')
