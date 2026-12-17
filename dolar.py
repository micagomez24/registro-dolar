import json, os, time, urllib.request
from datetime import datetime, timedelta, timezone

import matplotlib
matplotlib.use("Agg")  # dibuja sin pantalla
import matplotlib.pyplot as plt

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

# Leer el historial (convierte filas del formato viejo)
filas = []
if os.path.exists("dolar.csv"):
    with open("dolar.csv") as f:
        for linea in f.read().splitlines():
            if not linea or linea.startswith("fecha,"):
                continue
            x = linea.split(",")
            if len(x) == 3:
                x = separar(x[0]) + x[1:]
            filas.append(x)

# Agregar el dato nuevo si no está repetido
d = consultar()
nueva = separar(d["fechaActualizacion"]) + [str(d["compra"]), str(d["venta"])]
if not filas or filas[-1][:2] != nueva[:2]:
    filas.append(nueva)

with open("dolar.csv", "w") as f:
    f.write("\n".join([ENCABEZADO] + [",".join(x) for x in filas]) + "\n")

# Gráfico
ultimas = filas[-30:]
x = range(len(ultimas))
compra = [float(f[2]) for f in ultimas]
venta = [float(f[3]) for f in ultimas]

plt.style.use("dark_background")
fig, ax = plt.subplots(figsize=(11, 5), dpi=150)
ax.plot(x, venta, color="#4ade80", lw=2.5, marker="o", label="Venta")
ax.plot(x, compra, color="#60a5fa", lw=2.5, marker="o", label="Compra")
ax.fill_between(x, compra, venta, color="#4ade80", alpha=0.15)

for serie, dy in ((venta, 10), (compra, -16)):
    ax.annotate(f"${serie[-1]:,.0f}", (x[-1], serie[-1]),
                textcoords="offset points", xytext=(0, dy),
                ha="center", fontweight="bold")

paso = max(1, len(ultimas) // 10)
ax.set_xticks(x[::paso], [f[0][:5] for f in ultimas[::paso]])
ax.set_title("Dólar blue: últimos 30 registros", fontsize=15, pad=15)
ax.set_ylabel("Pesos")
ax.margins(y=0.2)
ax.grid(alpha=0.2)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig("grafico.png")
