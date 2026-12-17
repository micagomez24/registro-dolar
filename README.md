# Registro automático del dólar blue

Guarda todos los días la cotización del dólar blue en un CSV, sin intervención manual y sin servidor propio.

## Qué problema resuelve
Consultar la cotización a mano no deja historial. Este proyecto la registra automáticamente para ver su evolución.

## Cómo funciona
1. GitHub Actions corre todos los días a las 18:00 de Argentina (puede demorarse).
2. `dolar.py` consulta la API pública [DolarApi](https://dolarapi.com).
3. Agrega una fila a `dolar.csv`: fecha, hora (ARG), compra y venta.
4. Actualiza el gráfico y guarda los cambios con un commit automático.

## Resultado
![Evolución del dólar blue](grafico.png)

## Cómo usarlo
Requiere Python 3, sin librerías externas.

```bash
git clone https://github.com/micagomez24/registro-dolar.git
cd registro-dolar
python3 dolar.py
```

También se puede ejecutar desde **Actions → diario → Run workflow**.

## Decisiones
- **GitHub Actions:** no depende de una computadora encendida.
- **CSV:** simple y compatible con cualquier planilla.
- **Biblioteca estándar:** no hay dependencias que instalar.
- **Reintentos:** hasta 3 ante fallos de la API.

## Mejoras implementadas
- [x] Encabezado en el CSV
- [x] Sin registros duplicados
- [x] Reintentos si la API no responde
- [x] Gráfico de evolución
