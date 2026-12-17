Registro automático del dólar blue

Guarda todos los días la cotización del dólar blue en un CSV, sin intervención manual y sin servidor propio.

## Qué problema resuelve
Consultar la cotización a mano no deja historial. Este proyecto la registra automáticamente para ver su evolución.

## Cómo funciona
1. GitHub Actions corre todos los días a las 18:00 de Argentina (puede demorarse).
2. `dolar.py` consulta la API pública [DolarApi](https://dolarapi.com).
3. Agrega una línea a `dolar.csv` (fecha en UTC, compra, venta).
4. Guarda el cambio con un commit automático.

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

## Mejoras pendientes
- [X] Agregar encabezado al CSV
- [ ] Evitar registros duplicados
- [ ] Reintentar si la API no responde
- [ ] Graficar la evolución
