import sys
import re

sys.stdin = open("duom_full.txt","r")
sys.stdout = open("mapout.txt","w")

for line in sys.stdin:
    line = line.strip()

    records = line.split('}}{{')

    for rec in records:
        rec = rec.strip('{}')

        marsrutas = re.search(r'\{marsrutas=([^}]*)\}', rec)
        siuntos = re.search(r'\{siuntu skaicius=([^}]*)\}', rec)
        svoris = re.search(r'\{svoris=([^}]*)\}', rec)
        zona = re.search(r'\{geografine zona=([^}]*)\}', rec)

        # ignoruojam jei kažko nėra
        if not (marsrutas and siuntos and svoris and zona):
            continue

        try:
            siuntos_val = float(siuntos.group(1))
            svoris_val = float(svoris.group(1))
        except ValueError:
            continue

        print('%s\t%s,%s,%s' % (marsrutas.group(1), siuntos_val, svoris_val, zona.group(1)))