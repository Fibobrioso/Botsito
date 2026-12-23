# HUSO-LIBRO-NAS100 · Anexo 2: la simulación de las dos reglas (D2)

> Anexo de `docs/validation/HUSO-LIBRO-NAS100.md`. Las dos simulaciones se hicieron el 2026-12-23,
> antes del ADR, con las velas públicas de Dukascopy de marzo y julio de 2023 y libros inventados,
> sin el control b). «80/50» y «90/50» son las dos reglas. La primera parte es el informe del agente
> que la repitió sin ver el guion de la sesión, en sus palabras («mía» es la suya); la segunda, el
> guion de la sesión. Las tablas de la sesión están en ADR-0104.

## Cifras de julio de 2023
720 casos de 1.000 libros. Mis cifras son las de mi pasada principal, escrita en disco a las 12:53:32, antes de abrir la carpeta de la sesión.

| Julio | Tope | Mía 80/50 | Sesión 80/50 | Mía 90/50 | Sesión 90/50 |
|---|---|---|---|---|---|
| Falsos en total, de 720.000 | 720 (1 por mil) | 3 (0,004 por mil) | 3 (0,004 por mil) | 1 | 0 |
| Peor caso repetido, de 10.000 | 50 (5 por mil) | 8 (0,8 por mil) | 2 (0,2 por mil) | 0 | 0 |
| Casos repetidos | - | 2 | 3 | los mismos | los mismos |
| Barajados que salen en su propio huso | aparte | 0 | 0 | 0 | 0 |

- Mi peor caso: libro en UTC+1, tasa 100 %, 20 filas, noche en 3 ratos, normal.
- El de la sesión: UTC+1, 93,5 %, 20 filas, noche en 3 ratos, normal.

**Pasada extra mía.** Repetir solo los casos con algún falso en 1.000 libros puede saltarse casos raros. Por eso pasé los 240 casos de julio con 20 filas, todos con 10.000 libros, y con seis formas de inventar la entrada de fuera.
- Regla 80/50: 299 falsos de 14,4 millones (0,02 por mil). El peor caso, 9 de 10.000 (0,9 por mil).
- Regla 90/50: 21 falsos de 14,4 millones. El peor caso, 1 de 10.000.
- Todos los falsos salen de noche en 3 ratos. Vienen de libros en UTC+1 (192), UTC+3 (80) y Nueva York (27).
- Ninguno viene de libros en UTC o en Madrid, ni de barajados, ni de día, ni de noche con filas sueltas.

**Marzo (solo informa).**

| Marzo, de 720.000 | Mía | Sesión |
|---|---|---|
| Falsos 80/50 | 33.483 (46,5 por mil) | 32.870 (45,7 por mil) |
| Falsos 90/50 | 12.294 | 11.956 |

- Son casi todos de UTC+1 declarado «Madrid». La sesión tiene además 1 de Nueva York.
- Hasta el 26 de marzo los dos relojes son el mismo, así que solo se leen mal las filas de después.
- Mi peor caso repetido: 8.680 de 10.000 con 80/50 y 5.337 con 90/50.
- Aquí la regla del 80 % es claramente peor que la del 90 %. Lo que protege es negarse si la distancia entre husos cambia dentro del mes.

## Libros que concluyen con el huso bueno
Julio, variante normal, en %, el peor de UTC y Madrid. Cada celda es 80/50 y 90/50. Mis cifras son las de la pasada «diez», que usa la misma distancia que la sesión.

| Franja y filas | Tasa 95 %: mía | Sesión | Tasa 93,5 %: mía | Sesión | Tasa 90 %: mía | Sesión |
|---|---|---|---|---|---|---|
| día, 20 | 99,8 / 92,7 | 99,7 / 93,2 | 98,6 / 85,7 | 99,2 / 83,8 | 95,4 / 67,1 | 95,0 / 65,6 |
| día, 100 | 100 / 98,7 | 100 / 99,0 | 100 / 92,9 | 100 / 94,5 | 99,9 / 57,8 | 99,9 / 57,2 |
| noche, 20 | 99,7 / 92,1 | 99,6 / 90,9 | 98,5 / 84,7 | 99,2 / 85,7 | 95,7 / 68,8 | 95,0 / 67,4 |
| noche en 3 ratos, 20 | 98,0 / 91,7 | 97,9 / 90,6 | 98,3 / 85,4 | 98,5 / 84,1 | 93,9 / 65,5 | 94,3 / 65,3 |

Con tasa del 100 %, las dos reglas dan lo mismo: 100 % de día, 99,9 % o más de noche, y del 97,9 al 99,2 % en 3 ratos.

## ¿Caben las diferencias en el azar?
- **Con la misma distancia, sí.** Comparé los 1.440 casos uno a uno. La diferencia típica entre mis recuentos y los suyos va de 0,89 a 0,98 veces la que da el puro azar, sin sesgo. Solo 2 de 859 comparaciones pasan de 3 desviaciones, las dos en marzo.
- **Con mi pasada principal, no del todo.** Yo puse la entrada de fuera de 0 a 5 puntos más allá de la tolerancia, y la sesión de 0 a 10. Se nota sobre todo con el minuto movido y la tasa baja. Por ejemplo, 474 contra 366 libros buenos de 1.000 (Madrid, 90 %, 100 filas, día, un minuto tarde).
- Al poner 0 a 10 en mi guion, la diferencia desaparece. Ese modo lo añadí después de ver el guion de la sesión; los falsos de julio siguen siendo 3.

## Repaso del guion de la sesión
No veo ningún error que cambie el veredicto.
- **Texto escrito en un huso y leído con otro:** bien. Usa el desfase de Madrid de la hora de pared, igual que el mío. La hora que no existe el 26 de marzo es de domingo de madrugada, con el mercado cerrado, y no toca ninguna fila.
- **25 y 26 de julio, sin fichero:** la sesión quita las filas que alguno de los dos husos lee en esos días. Yo las dejé, y cuentan como no dentro. Es la única diferencia de método, aparte de la distancia. Repetí la pasada extra quitándolas: el peor caso es 8 de 10.000, así que no cambia nada.
- **Qué cuenta como falso:** bien. Nueva York, UTC+1 y UTC+3 lo son siempre que se declaren; un barajado en otro huso también; en su propio huso va aparte. En sus CSV, ese «aparte» está dentro de `bien_80` y `bien_90` de las filas barajadas: no hay que leerlo como acierto. Hoy es 0.
- **Umbrales:** bien. Son cuentas con enteros, y el 80 % y el 50 % justos entran.
- **Entrada fuera de su vela:** otra elección razonable no cambia los falsos. Probé seis: de 0 a 5 puntos, justo en el borde, de 5 a 100, el precio de una vela vecina, el de cualquier vela de la franja, y el de la vela que lee el huso equivocado, que es la más adversa y no es realista. Los totales van de 0,013 a 0,027 por mil. Sí cambia cuántos libros concluyen cuando hay un minuto movido: conviene decirlo si el ADR cita esas tasas.

**En mi guion** no encontré errores. La distancia de 0 a 5 es una elección, no un fallo.

## Límites, para el informe
1. Las dos simulaciones comparten supuestos: precio repartido por igual dentro de la vela, filas independientes, y las franjas y los ratos de 90 minutos de ENS. Antes de escribir la mía leí el borrador del ADR, `huso_por_velas.py`, líneas sueltas de T5.md y un trozo de `ataque_t5.py`. Que coincidan no prueba esos supuestos.
2. En julio, UTC y Madrid están a dos horas. En enero están a una, y el criterio de la PARADA no lo mide. En marzo, con tres semanas a una hora, ningún libro en UTC ni en Madrid se declaró mal, ni en la sesión ni en mis dos pasadas revisadas por huso.
3. Ninguna de las dos usa el lector real: solo la cuenta.

## El guion de la sesión

Con `python simular.py` y la carpeta de las velas de 2023.

```python
"""D2 de trabajo/huso-libro-nas100: la regla del 80 % y la del 90 %, con libros INVENTADOS dentro de las
velas publicas de 2023. Sin el control b), que es el peor caso. No se prueba ningun otro umbral.

    uv run python simular.py <carpeta de velas> <carpeta de salida>

Un libro son n filas comparables. La fila: un minuto i con vela, de lunes a viernes en Madrid y en su
franja; la mitad son compras, que llevan 1,5 puntos. Con probabilidad `tasa` la entrada cae en su vela;
si no, queda fuera de la vela y de la tolerancia, de 0 a 10 puntos mas alla, por un lado al azar.
"""

from __future__ import annotations

import csv
import hashlib
import sys
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np

from botsito.data.dukascopy import decodificar_bi5, es_plana_sin_volumen

ESCALA = 1000
TOL = 2 * ESCALA
SPREAD = 1500
MADRID = "Europe/Madrid"
FIJOS = {"UTC": 0, "UTC+1": 60, "UTC+3": 180}
VERDADES = ("UTC", MADRID, "America/New_York", "UTC+1", "UTC+3")
TASAS = (1.0, 0.95, 0.935, 0.90)
FILAS = (20, 50, 100)
FRANJAS = {"dia": (range(8, 22), 0), "noche": (range(0, 8), 0), "noche, 3 ratos": (range(0, 8), 3)}
VARIANTES = ("normal", "un minuto tarde", "un minuto pronto", "barajado")
MARGEN = 1440  # minutos de relleno a cada lado


class Mes:
    def __init__(self, carpeta: Path, mes: str) -> None:
        primero = date.fromisoformat(f"{mes}-01")
        dias = [primero - timedelta(days=1)]
        d = primero
        while d.isoformat()[:7] == mes:
            dias.append(d)
            d += timedelta(days=1)
        self.inicio = datetime(dias[0].year, dias[0].month, dias[0].day, tzinfo=UTC)
        total = MARGEN * 2 + len(dias) * 1440
        self.baja = np.full(total, -1, dtype=np.int64)
        self.alta = np.full(total, -1, dtype=np.int64)
        self.leido = np.ones(total, dtype=bool)
        base = int(self.inicio.timestamp()) // 60
        self.sin_leer = []
        for k, dia in enumerate(dias):
            f = carpeta / f"{dia.isoformat()}.bi5"
            if not f.exists():
                self.sin_leer.append(dia.isoformat())
                self.leido[MARGEN + k * 1440 : MARGEN + (k + 1) * 1440] = False
                continue
            for v in decodificar_bi5(f.read_bytes(), dia)[0]:
                if not es_plana_sin_volumen(v):
                    i = MARGEN + int(v.inicio) - base
                    self.baja[i], self.alta[i] = int(v.minima), int(v.maxima)
        madrid = ZoneInfo(MADRID)
        self.dia_mad = np.zeros(total, dtype=np.int64)
        self.hora_mad = np.zeros(total, dtype=np.int64)
        self.sem_mad = np.zeros(total, dtype=np.int64)
        self.del_mes = np.zeros(total, dtype=bool)
        self.pared_mad = np.zeros(total, dtype=np.int64)  # desfase de Madrid para una hora de PARED
        self.desf = {z: np.zeros(total, dtype=np.int64) for z in VERDADES}
        for a in range(0, total, 60):
            t = self.inicio + timedelta(minutes=a - MARGEN)
            m = t.astimezone(madrid)
            s = slice(a, a + 60)
            self.dia_mad[s], self.hora_mad[s] = m.toordinal(), m.hour
            self.sem_mad[s], self.del_mes[s] = m.weekday(), m.strftime("%Y-%m") == mes
            pared = t.replace(tzinfo=madrid)
            self.pared_mad[s] = int(pared.utcoffset().total_seconds()) // 60
            for z in VERDADES:
                self.desf[z][s] = (
                    FIJOS[z] if z in FIJOS
                    else int(t.astimezone(ZoneInfo(z)).utcoffset().total_seconds()) // 60
                )


def lecturas(m: Mes, i: np.ndarray, verdad: str, mueve: int) -> tuple[np.ndarray, np.ndarray]:
    """El minuto UTC que sale al leer con UTC y con Madrid un texto escrito en `verdad`."""
    texto = i + m.desf[verdad][i] + mueve
    return texto, texto - m.pared_mad[texto]


def candidatos(m: Mes, horas: range, verdad: str, mueve: int) -> np.ndarray:
    i = np.arange(MARGEN, len(m.baja) - MARGEN)
    i = i[(m.baja[i] >= 0) & m.del_mes[i] & (m.sem_mad[i] < 5) & np.isin(m.hora_mad[i], list(horas))]
    u, a = lecturas(m, i, verdad, mueve)
    vale = (m.dia_mad[u] == m.dia_mad[a]) & m.del_mes[u] & m.del_mes[a] & m.leido[u] & m.leido[a]
    return i[vale]


def sortear(azar: np.random.Generator, cand: np.ndarray, libros: int, n: int, ratos: int) -> np.ndarray:
    if not ratos:
        return cand[azar.integers(0, len(cand), (libros, n))]
    trozos = []
    for k in range(ratos):
        cuantas = n // ratos + (k < n % ratos)
        a = azar.integers(0, len(cand), libros)
        fin = np.searchsorted(cand, cand[a] + 90)
        trozos.append(cand[a[:, None] + (azar.random((libros, cuantas)) * (fin - a)[:, None]).astype(np.int64)])
    return np.concatenate(trozos, axis=1)


def caso(m: Mes, mes: str, verdad: str, tasa: float, n: int, franja: str, variante: str, libros: int, vuelta: str) -> dict:
    texto = f"{mes}|{verdad}|{tasa}|{n}|{franja}|{variante}|{vuelta}"
    azar = np.random.default_rng(int.from_bytes(hashlib.sha256(texto.encode()).digest()[:8], "big"))
    mueve = {"un minuto tarde": 1, "un minuto pronto": -1}.get(variante, 0)
    horas, ratos = FRANJAS[franja]
    i = sortear(azar, candidatos(m, horas, verdad, mueve), libros, n, ratos)
    lo, hi = m.baja[i], m.alta[i]
    precio = lo + (azar.random(i.shape) * (hi - lo + 1)).astype(np.int64)
    precio += SPREAD * (azar.random(i.shape) < 0.5)
    falla = azar.random(i.shape) >= tasa
    lejos = TOL + 1 + (azar.random(i.shape) * 10 * ESCALA).astype(np.int64)
    precio = np.where(falla, np.where(azar.random(i.shape) < 0.5, lo - lejos, hi + lejos), precio)
    if variante == "barajado":
        precio = azar.permuted(precio, axis=1)
    dentro = []
    for j in lecturas(m, i, verdad, mueve):
        hay = m.baja[j] >= 0
        dentro.append((hay & (m.baja[j] - TOL <= precio) & (precio <= m.alta[j] + TOL)).sum(axis=1))
    u, a = dentro
    fila = {"mes": mes, "escrito_en": verdad, "tasa": tasa, "filas": n, "franja": franja,
            "variante": variante, "libros": libros,
            "dentro_utc": round(100 * u.mean() / n, 1), "dentro_madrid": round(100 * a.mean() / n, 1)}
    for regla in (80, 90):
        da_utc = (100 * u >= regla * n) & (2 * a <= n)
        da_mad = (100 * a >= regla * n) & (2 * u <= n)
        suyo = {"UTC": da_utc, MADRID: da_mad}.get(verdad, np.zeros(libros, dtype=bool))
        otros = (da_utc | da_mad) & ~suyo
        fila[f"bien_{regla}"] = int(suyo.sum())
        fila[f"falsos_{regla}"] = int(otros.sum())
        fila[f"no_concluye_{regla}"] = libros - int(suyo.sum()) - int(otros.sum())
    return fila


def main() -> None:
    carpeta, salida = Path(sys.argv[1]), Path(sys.argv[2])
    salida.mkdir(parents=True, exist_ok=True)
    primera, repetidos = [], []
    for mes in ("2023-07", "2023-03"):
        m = Mes(carpeta, mes)
        print(f"{mes}: dias sin leer: {len(m.sin_leer)}")
        for verdad in VERDADES:
            for variante in VARIANTES:
                for franja in FRANJAS:
                    for n in FILAS:
                        for tasa in TASAS:
                            args = (m, mes, verdad, tasa, n, franja, variante)
                            f = caso(*args, 1000, "1")
                            primera.append(f)
                            if f["falsos_80"] or f["falsos_90"]:
                                repetidos.append(caso(*args, 10000, "2"))
    for nombre, filas in (("primera", primera), ("repetidos", repetidos)):
        with (salida / f"{nombre}.csv").open("w", newline="\n", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(primera[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(filas)
    for mes in ("2023-07", "2023-03"):
        p = [f for f in primera if f["mes"] == mes]
        r = [f for f in repetidos if f["mes"] == mes]
        print(f"\n== {mes}: {len(p)} casos, {sum(f['libros'] for f in p)} libros; repetidos {len(r)}")
        for regla in (80, 90):
            k = f"falsos_{regla}"
            print(f"regla {regla}: falsos {sum(f[k] for f in p)}; repetidos: falsos {sum(f[k] for f in r)} de "
                  f"{sum(f['libros'] for f in r)}, peor caso {max((f[k] for f in r), default=0)} de 10000")
            bar = [f for f in p if f["variante"] == "barajado"]
            print(f"   barajados que salen en su propio huso: {sum(f[f'bien_{regla}'] for f in bar)} de "
                  f"{sum(f['libros'] for f in bar if f['escrito_en'] in ('UTC', MADRID))}")
        for f in sorted(r, key=lambda f: -f["falsos_80"])[:12]:
            print("  ", {k: v for k, v in f.items() if k not in ("mes", "libros")})
        print("  concluye con el huso bueno, % (el peor de UTC y Madrid), regla 80 / regla 90")
        for variante in VARIANTES[:3]:
            for franja in FRANJAS:
                for n in FILAS:
                    celdas = []
                    for tasa in TASAS:
                        s = [f for f in p if (f["variante"], f["franja"], f["filas"], f["tasa"]) == (variante, franja, n, tasa) and f["escrito_en"] in ("UTC", MADRID)]
                        celdas.append(" / ".join(f"{min(f[f'bien_{g}'] for f in s) / 10:.1f}" for g in (80, 90)))
                    print(f"  {variante:17s} {franja:15s} {n:4d} | " + " | ".join(celdas))


if __name__ == "__main__":
    main()
```

## El spread doble

Lo midió el agente que contrastó los textos, con el guion de la sesión, y lo repitió la sesión con la
misma salida. 2.000 libros por caso; el peor de UTC y Madrid. Cada línea: el spread en unidades (1500 es
el de la premisa), la franja, las filas y cuántos de cada 100 libros concluyen con el 80 y con el 90 %.

```
1500 eeuu, 15 a 21 20 80: 100.0 90: 100.0
1500 eeuu, 15 a 21 50 80: 100.0 90: 100.0
1500 eeuu, 15 a 21 100 80: 100.0 90: 100.0
1500 europa, 8 a 14 20 80: 100.0 90: 100.0
1500 europa, 8 a 14 50 80: 100.0 90: 100.0
1500 europa, 8 a 14 100 80: 100.0 90: 100.0
1500 dia 20 80: 100.0 90: 100.0
1500 dia 50 80: 100.0 90: 100.0
1500 dia 100 80: 100.0 90: 100.0
1500 noche 20 80: 100.0 90: 100.0
1500 noche 50 80: 100.0 90: 100.0
1500 noche 100 80: 100.0 90: 100.0
3000 eeuu, 15 a 21 20 80: 98.25 90: 79.6
3000 eeuu, 15 a 21 50 80: 99.9 90: 81.15
3000 eeuu, 15 a 21 100 80: 100.0 90: 83.15
3000 europa, 8 a 14 20 80: 68.9 90: 26.35
3000 europa, 8 a 14 50 80: 69.05 90: 8.25
3000 europa, 8 a 14 100 80: 70.5 90: 1.2
3000 dia 20 80: 88.7 90: 49.35
3000 dia 50 80: 94.2 90: 33.85
3000 dia 100 80: 97.85 90: 22.65
3000 noche 20 80: 26.85 90: 3.65
3000 noche 50 80: 8.35 90: 0.15
3000 noche 100 80: 1.9 90: 0.0
```

```python
"""El spread doble (3 puntos en la mitad de las filas) con las dos reglas, con el guion de la sesion.

Argumento: la carpeta de las velas publicas de 2023. Todas las entradas, dentro de su vela antes del
spread. Solo imprime; no escribe nada."""

import sys
from pathlib import Path

import simular

m = simular.Mes(Path(sys.argv[1]), "2023-07")
simular.FRANJAS["eeuu, 15 a 21"] = (range(15, 22), 0)
simular.FRANJAS["europa, 8 a 14"] = (range(8, 15), 0)
for spread in (1500, 3000):
    simular.SPREAD = spread
    for franja in ("eeuu, 15 a 21", "europa, 8 a 14", "dia", "noche"):
        for n in (20, 50, 100):
            r = [simular.caso(m, "2023-07", v, 1.0, n, franja, "normal", 2000, "repaso") for v in ("UTC", simular.MADRID)]
            print(spread, franja, n, "80:", min(x["bien_80"] for x in r) / 20, "90:", min(x["bien_90"] for x in r) / 20)
```

## Un minuto movido, con entradas fuera de su vela

De los CSV de la sesión, sin el control b): julio, UTC y Madrid, 1.000 libros por caso. De cada 100 libros, cuántos concluyen,
del que menos al que más, según cuántas entradas caen en su vela antes de mover la hora.

| Franja | Regla | el 100 % | el 95 % | el 93,5 % | el 90 % |
|---|---|---|---|---|---|
| de día | 80 % | 81 a 95 | 65 a 73 | 53 a 66 | 28 a 56 |
| de día | 90 % | 8 a 42 | 1 a 26 | 0 a 24 | 0 a 16 |
| de noche | 80 % | 98 a 100 | 91 a 100 | 88 a 99 | 79 a 92 |
| de noche | 90 % | 82 a 94 | 34 a 59 | 24 a 56 | 5 a 39 |
| de noche en tres ratos | 80 % | 95 a 100 | 90 a 99 | 86 a 98 | 78 a 89 |
| de noche en tres ratos | 90 % | 82 a 90 | 41 a 60 | 28 a 54 | 8 a 40 |

Depende de lo lejos que se ponga la entrada de fuera, que es una elección.

## Con el control b)

Lo pidió la revisión. La sesión lo midió con el guion de abajo, regla del 80 %, 400 libros por caso: el
error por el azar llega a unos 3 puntos. El revisor, con su propia cuenta del control pero con las velas y el
sorteo de `simular.py`, sacó que pasan el control 98,8 y
99,8 de cada 100 (de noche, 20 filas; UTC y Madrid) y, en tres ratos, 86,5 y 93,5 con 20 filas, 96,5 y 97,2
con 50, y 95,2 y 98,0 con 100. En lo demás, 100.

```
franja, filas, escrito en | pasa el control | concluye 100 %: sin / con | 93,5 %: sin / con
dia               20 UTC            | 100.0 | 100.0 / 100.0 |  98.8 /  98.8
dia               20 Europe/Madrid  | 100.0 | 100.0 / 100.0 |  99.8 /  99.8
dia               50 UTC            | 100.0 | 100.0 / 100.0 | 100.0 / 100.0
dia               50 Europe/Madrid  | 100.0 | 100.0 / 100.0 | 100.0 / 100.0
dia              100 UTC            | 100.0 | 100.0 / 100.0 | 100.0 / 100.0
dia              100 Europe/Madrid  | 100.0 | 100.0 / 100.0 | 100.0 / 100.0
noche             20 UTC            |  97.5 |  99.8 /  97.5 |  99.0 /  97.0
noche             20 Europe/Madrid  |  98.8 | 100.0 /  98.8 |  99.2 /  98.0
noche             50 UTC            | 100.0 | 100.0 / 100.0 | 100.0 / 100.0
noche             50 Europe/Madrid  | 100.0 | 100.0 / 100.0 | 100.0 / 100.0
noche            100 UTC            | 100.0 | 100.0 / 100.0 | 100.0 / 100.0
noche            100 Europe/Madrid  | 100.0 | 100.0 / 100.0 | 100.0 / 100.0
noche, 3 ratos    20 UTC            |  90.2 |  98.0 /  90.2 |  98.0 /  90.2
noche, 3 ratos    20 Europe/Madrid  |  94.5 |  99.0 /  94.5 |  98.5 /  93.5
noche, 3 ratos    50 UTC            |  93.2 | 100.0 /  93.2 | 100.0 /  93.2
noche, 3 ratos    50 Europe/Madrid  |  98.2 |  99.8 /  98.2 | 100.0 /  98.2
noche, 3 ratos   100 UTC            |  95.8 |  99.0 /  95.8 |  99.2 /  95.8
noche, 3 ratos   100 Europe/Madrid  |  99.5 | 100.0 /  99.5 | 100.0 /  99.5
```

```python
"""Los libros que concluyen con el huso bueno, sin y con el control b). Julio de 2023, regla del 80 %.

    uv run python con_control_b.py <carpeta de velas>

Mismas filas y mismo precio que simular.py. El control b), como `controlar` de scripts/huso_nas100.py:
los dos husos, los dos modos, 1.000 libros inventados con las horas de ese libro, 99 de cada 100. No se
prueba el huso al que le falte la vela en mas del 10 % de las filas, y entonces no se puede declarar.
"""

import sys
from pathlib import Path

import numpy as np
from simular import ESCALA, FRANJAS, MADRID, SPREAD, TOL, Mes, candidatos, lecturas, sortear

LIBROS, INVENTADOS, MINIMO = 400, 1000, 990


def dentro(m, j, precio):
    return (m.baja[j] >= 0) & (m.baja[j] - TOL <= precio) & (precio <= m.alta[j] + TOL)


def aciertos(azar, m, suyo, otro):
    n, peor = len(suyo), INVENTADOS
    lo, hi, hay = m.baja[suyo], m.alta[suyo], m.baja[suyo] >= 0
    for modo in ("dentro", "borde"):
        if modo == "dentro":
            p = lo + (azar.random((INVENTADOS, n)) * (hi - lo + 1)).astype(np.int64)
        else:
            p = np.where(azar.random((INVENTADOS, n)) < 0.5, hi + SPREAD, lo)
        p = np.where(hay, p, 0)
        a, b = dentro(m, suyo, p).sum(axis=1), dentro(m, otro, p).sum(axis=1)
        peor = min(peor, int(((100 * a >= 80 * n) & (2 * b <= n)).sum()))
    return peor


def main() -> None:
    m = Mes(Path(sys.argv[1]), "2023-07")
    print("franja, filas, escrito en | pasa el control | concluye 100 %: sin / con | 93,5 %: sin / con")
    for franja, (horas, ratos) in FRANJAS.items():
        for n in (20, 50, 100):
            for k, verdad in enumerate(("UTC", MADRID)):
                azar = np.random.default_rng([20261223, n, k, len(franja)])
                i = sortear(azar, candidatos(m, horas, verdad, 0), LIBROS, n, ratos)
                u, a = lecturas(m, i, verdad, 0)
                suyo, otro = (u, a) if verdad == "UTC" else (a, u)
                assert (suyo == i).all()
                pasa = np.zeros(LIBROS, dtype=bool)
                for q in range(LIBROS):
                    husos = [(suyo[q], otro[q]), (otro[q], suyo[q])]
                    prueba = [10 * (m.baja[s] < 0).sum() <= n for s, _ in husos]
                    pasa[q] = prueba[0] and all(
                        aciertos(azar, m, s, o) >= MINIMO for (s, o), si in zip(husos, prueba) if si
                    )
                lo, hi = m.baja[i], m.alta[i]
                bien = lo + (azar.random(i.shape) * (hi - lo + 1)).astype(np.int64)
                bien += SPREAD * (azar.random(i.shape) < 0.5)
                celdas = []
                for tasa in (1.0, 0.935):
                    lejos = TOL + 1 + (azar.random(i.shape) * 10 * ESCALA).astype(np.int64)
                    mal = np.where(azar.random(i.shape) < 0.5, lo - lejos, hi + lejos)
                    p = np.where(azar.random(i.shape) >= tasa, mal, bien)
                    s, o = dentro(m, suyo, p).sum(axis=1), dentro(m, otro, p).sum(axis=1)
                    si = (100 * s >= 80 * n) & (2 * o <= n)
                    celdas.append(f"{100 * si.mean():5.1f} / {100 * (si & pasa).mean():5.1f}")
                print(f"{franja:15s} {n:4d} {verdad:14s} | {100 * pasa.mean():5.1f} | " + " | ".join(celdas), flush=True)


if __name__ == "__main__":
    main()
```
