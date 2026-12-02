<div align="center">

# ARES-U

**Un agente que aprende jugando un Pokémon y llega mejor preparado al siguiente**

8 juegos · 5 generaciones · 4 consolas · solo pantalla y botones

[Informe (IEEE, 5 págs.)](entregables/ARES-U_informe.pdf) ·
[Presentación](entregables/ARES-U_presentacion.pdf) ·
[Cómo reproducir](docs/REPRODUCIR.md) ·
[**Cómo ejecutar**](EJECUTAR.md)

</div>

---

Proyecto del curso **IPD434 Seminario de Soft Computing** (UTFSM, 2026-2). Autor: **Cristóbal Moraga** (Rol USM 202130008-2).

## La pregunta

Los agentes que juegan Pokémon se especializan en **un** juego: el aprendizaje por refuerzo parte de cero en cada ROM
con recompensas escritas a mano, y los LLM juegan con *harnesses* que traducen la RAM a texto sin aprender entre
partidas. La saga, sin embargo, conserva la mecánica (menús, cuadrícula, tipos, combate) y cambia el contenido y la
consola. **¿Puede un agente que solo ve la pantalla aprender en un juego y llegar mejor preparado a otro que nunca
vio, como una persona que ya jugó la saga?**

## Arquitectura

```mermaid
flowchart LR
    S[Pantalla RGB] --> V[Visión genérica<br/>cámara, texto, menús, barras de PS]
    V --> KB[Base de conocimiento<br/>qué hace cada botón]
    V --> CNN[Red CNN + PPO<br/>explorar y combatir]
    V --> TR[Transformer<br/>reglas de combate]
    KB --> B[Botones]
    CNN --> B
    TR --> B
    KB -. se transfiere de juego en juego .-> KB
```

| Pieza | Técnica (IPD434) | Qué aprende |
|---|---|---|
| Base de conocimiento | transferencia, bandido UCB | qué hace cada botón en cada tipo de pantalla; entra al juego nuevo como *creencia acotada* |
| Red CNN + PPO | redes convolucionales, aprendizaje por refuerzo | explorar desde píxeles; ajustada para combatir premiando bajar la barra de PS rival |
| Transformer de combate | Transformers, transferencia | reglas de tipos y estadísticas sobre atributos, sin nombres de especies |
| Población evolutiva | computación evolutiva | torneo, mutación, elitismo y fusión de propuestas entre generaciones |

## Resultados principales

| Resultado | Evidencia |
|---|---|
| El combate aprendido en Gen 1 sirve con especies de **Gen 3 nunca vistas** | 0,536 de victorias contra la heurística Greedy (0,5 = empate), $p_{Holm}=0{,}003$ |
| **20× menos ataques** contra un Pokémon inmune que el azar, en especies nuevas | 0,17 % frente a 3,47 % (DQN del curso: 1,28 %) |
| Lo aprendido en juegos anteriores **acelera el siguiente** | 12 % menos tiempo hasta caminar en el mundo; más rápido en 41 de 70 partidas, $p=0{,}004$ |
| … también en la **Nintendo DS**, nunca usada para diseñar | $p=0{,}038$ |
| Transferir **con medida** importa | copiar todo: 63 % más lento; creencia acotada: 12 % más rápido |
| La red **entrenada para combatir** desde la pantalla es la mejor técnica | Elo más alto del benchmark; gana el rival de Rojo 6 de 10 veces, donde ninguna otra técnica ganó |

El informe incluye también los resultados que **no** se cumplieron (transferencia ingenua, exploración heredada, población evolutiva) y su análisis.

## Estructura

```
ares_u/            agente y experimentos
  pixel/           agente solo-píxeles: entorno, visión, base de conocimiento, tareas T1/T2
  battle/          Transformer de combate (E1) y tests pareados
  nav/             CNN + PPO de exploración (E3/E4)
  gal/             capa común de emuladores (mGBA, DeSmuME)
core/              motor de combate (simulador Gen 3) y puente con mGBA
scripts/           experimentos, informes, figuras y videos de demostración
tests/             270 tests
resultados/        resúmenes y tablas por partida de cada experimento
informe/           fuentes LaTeX del informe (IEEEtran) y de la presentación
docs/              protocolo, pre-registro, guía de reproducción, investigación
entregables/       informe y presentación en PDF
```

## Ejecutar (guía rápida)

En Windows, con **Python 3.12** y tus propias ROMs en la carpeta que contiene a `ARES-U`:

1. Doble clic en **`setup.bat`**: instala todo y ejecuta `scripts/verificar.py`, que revisa el entorno, identifica
   las ROMs por su sha256 y **repite un resultado del informe** (el agente llega al mundo de Pokémon Rojo en el
   fotograma 7.850, el mismo registrado).
2. **`DEMO_PIXEL.bat`**: el agente jugando en vivo, con y sin experiencia previa.
3. **[`resultados/`](resultados/)**: resúmenes y tablas por partida de todos los experimentos.

Detalle paso a paso en **[EJECUTAR.md](EJECUTAR.md)**. Los binarios del emulador (mGBA) vienen precompilados
([native/BINARIOS.md](native/BINARIOS.md)).

## Instalación desde el código fuente (opcional)

Requisitos: Windows o Linux, Python 3.12, CMake y un compilador C (MinGW en Windows).

```bash
python -m venv .venv
.venv/Scripts/pip install -e .[dev,nds]          # en Linux: .venv/bin/pip
git clone https://github.com/mgba-emu/mgba native/vendor/mgba
git -C native/vendor/mgba checkout 26b7884bc25a5933960f3cdcd98bac1ae14d42e2
cmake -S native/multi -B native/build_multi && cmake --build native/build_multi
cmake -S native -B native/build && cmake --build native/build
pytest -q
```

GPU opcional (AMD/Intel en Windows): `pip install -e .[directml]`.

## Reproducir

```bash
python scripts/pixel_transfer.py run --tag x2 --seeds 0 1 2 3 4 5 6 7 8 9    # transferencia, 8 juegos
python scripts/pixel_t3.py run --seeds 0 1 2 3 4 5 6 7 8 9                     # combate desde puntos de control
python scripts/pixel_battle_ppo.py --minutes 90 --envs 14                      # entrenamiento de combate (GPU)
python -m scripts.ares_u_scorecard                                             # tablero de veredictos y cifras
```

Detalle completo, tiempos y salidas en [docs/REPRODUCIR.md](docs/REPRODUCIR.md).

## Demostración

- `python scripts/demo_final.py`: video por resultado (transferencia, exploración, combate).
- `python scripts/demo_saga.py all`: un capítulo por cada uno de los 8 juegos.
- `DEMO_PIXEL.bat`: carrera en vivo, mismo agente sin y con experiencia previa.

## Créditos

Emulación con [mGBA](https://github.com/mgba-emu/mgba) y [DeSmuME](https://github.com/TASEmulators/desmume)
(py-desmume). Símbolos y mapas de Gen 3 derivados de los proyectos de decompilación
[pret](https://github.com/pret). 

## Licencia

[MIT](LICENSE) © 2026 Cristóbal Moraga
