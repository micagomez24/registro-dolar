import json, os, time, urllib.request

ENCABEZADO = "fecha,compra,venta"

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
        filas = [l for l in f.read().splitlines() if l and l != ENCABEZADO]

d = consultar()
if not filas or filas[-1].split(",")[0] != d["fechaActualizacion"]:
    filas.append(f"{d['fechaActualizacion']},{d['compra']},{d['venta']}")

with open("dolar.csv", "w") as f:
    f.write("\n".join([ENCABEZADO] + filas) + "\n")

ultimas = [l.split(",") for l in filas[-30:]]
fechas = ", ".join(f'"{x[0][8:10]}/{x[0][5:7]}"' for x in ultimas)
ventas = ", ".join(x[2] for x in ultimas)
with open("grafico.md", "w") as f:
    f.write(f"""# Dólar blue (venta)

```mermaid
xychart-beta
    x-axis [{fechas}]
    y-axis "Pesos"
    line [{ventas}]
```
""")
