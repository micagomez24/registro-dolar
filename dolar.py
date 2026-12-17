import json, urllib.request

req = urllib.request.Request("https://dolarapi.com/v1/dolares/blue",
                             headers={"User-Agent": "registro-dolar"})
with urllib.request.urlopen(req, timeout=10) as r:
    d = json.load(r)

with open("dolar.csv", "a") as f:
    f.write(f"{d['fechaActualizacion']},{d['compra']},{d['venta']}\n")
