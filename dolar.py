import json, os, time, urllib.request
from datetime import datetime, timedelta, timezone

ENCABEZADO = "fecha,hora (ARG),compra,venta"
ARG = timezone(timedelta(hours=-3))

def separar(iso):
    t = datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(ARG)
    return [t.strftime("%d/%m/%Y"), t.strftime("%H:%M")]

def consultar():
    req = urllib.request.Request("https://dolarapi.com/v1/dolares/blue",
                                 headers={"User-Agent": "registro-dolar"})
    for intento in range(3):
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                return json.load(r)
        except OSError:
            if intento == 2:
                raise
            time.sleep(5)

filas = []
if os.path.exists("dolar.csv"):
    with open("dolar.csv") as f:
        for linea in f.read().splitlines():
            if not linea or linea.startswith("fecha,"):
                continue
            x = linea.split(",")
            if len(x) == 3:  # formato viejo: fecha ISO, compra, venta
                x = separar(x[0]) + x[1:]
            filas.append(x)

d = consultar()
nueva = separar(d["fechaActualizacion"]) + [str(d["compra"]), str(d["venta"])]
if not filas or filas[-1][:2] != nueva[:2]:
    filas.append(nueva)

with open("dolar.csv", "w") as f:
    f.write("\n".join([ENCABEZADO] + [",".join(x) for x in filas]) + "\n")

ultimas = filas[-30:]
fechas = ", ".join(f'"{x[0][:5]}"' for x in ultimas)
ventas = ", ".join(x[3] for x in ultimas)
with open("grafico.md", "w") as f:
    f.write(f"""# Dólar blue (venta)

```mermaid
xychart-beta
    x-axis [{fechas}]
    y-axis "Pesos"
    line [{ventas}]
```
""")
