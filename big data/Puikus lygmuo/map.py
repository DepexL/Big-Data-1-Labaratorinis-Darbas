import sys
import re

sys.stdin = open("duom_full.txt","r")
sys.stdout = open("mapout.txt","w")

for line in sys.stdin:
    line = line.strip()

    records = line.split('}}{{')

    for rec in records:
        rec = rec.strip('{}')

        zona = re.search(r'\{geografine zona=([^}]*)\}', rec)
        diena = re.search(r'\{sustojimo savaites diena=([^}]*)\}', rec)
        siuntos = re.search(r'\{siuntu skaicius=([^}]*)\}', rec)
        klientai = re.search(r'\{Sustojimo klientu skaicius=([^}]*)\}', rec)

        if not (zona and diena and siuntos and klientai):
            continue

        zona_val = zona.group(1).strip()
        diena_val = diena.group(1).strip()
        siuntos_val = siuntos.group(1).strip()
        klientai_val = klientai.group(1).strip()

        # ignoruojam jei bent viena reikšmė tuščia
        if zona_val == "" or diena_val == "" or siuntos_val == "" or klientai_val == "":
            continue

        try:
            siuntos_val = float(siuntos_val)
            klientai_val = float(klientai_val)
        except ValueError:
            continue

        print('%s,%s\t%s,%s' % (zona_val, diena_val, siuntos_val, klientai_val))