# Cómo ejecutar ARES-U (guía rápida para evaluar)

Probado en Windows 10/11 x64. No hace falta compilar: los binarios del emulador vienen incluidos.

## 1. Requisitos

- **Python 3.12** (https://www.python.org/downloads/; marcar *Add to PATH*).
- **ROMs propias** de los juegos (no se distribuyen). Deben llamarse así:

| Juego | Nombre de archivo esperado |
|---|---|
| Rojo | `Pokemon Rojo (ESP).gb` |
| Cristal | `Pokemon - Edicion Cristal (Spain).gbc` |
| Rojo Fuego | `Pokemon - FireRed Version (USA).gba` |
| Esmeralda | `Pokemon - Emerald Version (USA, Europe).gba` |
| Platino | `3787 - Pokemon - Edicion Platino (Spain).nds` |
| HeartGold | `4832 - Pokemon - Edicion Oro HeartGold (Spain) [b].nds` |
| Negro | `5597 - Pokemon - Edicion Negra (Spain) (NDSi Enhanced) [b].nds` |
| Negro 2 | `z120 - Pokemon - Edicion Negra 2 (Spain) (NDSi Enhanced) [b].nds` |

Por defecto se buscan en la carpeta **que contiene** a `ARES-U`. Para otra carpeta:
`set ARES_ROM_DIR=C:\ruta\a\mis\roms`. El verificador compara el sha256 de cada ROM con la versión exacta usada en
el informe; con otra versión el agente funciona, pero los números pueden diferir.

## 2. Instalar y verificar (un doble clic)

```
setup.bat
```

Crea `.venv`, instala las dependencias y ejecuta `scripts\verificar.py`, que:

1. revisa Python, paquetes y binarios;
2. identifica qué ROMs están y si son la versión exacta;
3. **repite un resultado del informe**: corre el agente en Pokémon Rojo y comprueba que llega al mundo en el
   fotograma **7.850**, el mismo registrado en el experimento (los emuladores son deterministas).

## 3. Ver al agente jugando

```
DEMO_PIXEL.bat
```

Carrera en vivo: el mismo agente con y sin experiencia previa en un juego (por ejemplo Esmeralda). El resultado
coincide fotograma a fotograma con el experimento registrado.

## 4. Revisar los resultados sin volver a correr nada

La carpeta [`resultados/`](resultados/) tiene los resúmenes de cada experimento (Markdown y JSON) y tablas por
partida en CSV, de donde salen las cifras del informe:

- `resultados/scorecard.md`: tablero de veredictos (cada hipótesis, su criterio y su resultado).
- `resultados/e7_transferencia/t1_por_partida.csv`: las 310 partidas de transferencia (juego, semilla, condición,
  fotogramas).
- `resultados/t3_combate/t3_por_partida.csv`: las 630 partidas de combate por técnica.

## 5. Repetir experimentos completos (opcional, horas de cómputo)

Ver [`docs/REPRODUCIR.md`](docs/REPRODUCIR.md). Ejemplo, transferencia en los 8 juegos:

```
.venv\Scripts\python.exe scripts\pixel_transfer.py run --tag x2 --seeds 0 1 2 3 4 5 6 7 8 9
.venv\Scripts\python.exe scripts\pixel_transfer.py report --tag x2
```

**Nota.** El combate desde puntos de control (T3) parte de partidas guardadas que, por derivar de las ROMs, no se
distribuyen; sus resultados están en `resultados/t3_combate/`. La transferencia (T1/T2) parte del encendido de la
consola y se reproduce completa solo con las ROMs.
