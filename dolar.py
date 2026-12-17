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

def leer(ruta="dolar.csv"):
    if not os.path.exists(ruta):
        return []
    with open(ruta) as f:
        filas = [l.split(",") for l in f.read().splitlines()
                 if l and not l.startswith("fecha,")]
    return [separar(x[0]) + x[1:] if len(x) == 3 else x for x in filas]

def agregar(filas, nueva):
    if filas and filas[-1][:2] == nueva[:2]:
        return filas
    return filas + [nueva]

def guardar(filas, ruta="dolar.csv"):
    with open(ruta, "w") as f:
        f.write("\n".join([ENCABEZADO] + [",".join(x) for x in filas]) + "\n")

def graficar(filas):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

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

def main():
    d = consultar()
    nueva = separar(d["fechaActualizacion"]) + [str(d["compra"]), str(d["venta"])]
    filas = agregar(leer(), nueva)
    guardar(filas)
    graficar(filas)

if __name__ == "__main__":
    main()
