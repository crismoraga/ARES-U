# T3: combate desde puntos de control (primer Pokémon ya en el equipo)

Mismo estado inicial, semilla y límite de seguridad (GB/GBA 24k fotogramas = 6,7 min de juego; DS 16k). CP-B: combate contra entrenador/rival (no se puede huir). CP-A: combate salvaje y luego juego libre.

## CP-B: tasa de victoria del combate del punto de control

| punto | azar | siempre A | PPO (E4) | agente sin KB | agente con KB previa |
|---|---|---|---|---|---|
| rojo_B | 0/10 | 0/10 | 0/10 | 0/10 | 0/10 |
| cristal_B | 0/10 | 0/10 | 2/10 (258 s) | 1/10 (101 s) | 3/10 (134 s) |
| firered_B | 0/10 | 10/10 (42 s) | 5/10 (260 s) | 6/10 (286 s) | 5/10 (373 s) |
| negro_B | 3/10 (210 s) | 10/10 (39 s) | 2/10 (134 s) | 1/10 (214 s) | 0/10 |

## CP-A: combates superados, capturas y derrotas por episodio (media)

| punto | agente | n | combates superados | capturas | derrotas totales | PS final |
|---|---|---|---|---|---|---|
| rojo_A | azar | 10 | 4.10 | 0.20 | 0/10 | 0.89 |
| rojo_A | siempre A | 10 | 14.20 | 0.00 | 0/10 | 0.88 |
| rojo_A | PPO (E4) | 10 | 7.60 | 0.20 | 0/10 | 0.96 |
| rojo_A | agente sin KB | 10 | 3.50 | 0.10 | 0/10 | 0.87 |
| rojo_A | agente con KB previa | 10 | 3.50 | 0.10 | 0/10 | 0.87 |
| cristal_A | azar | 10 | 3.30 | 0.00 | 0/10 | 0.99 |
| cristal_A | siempre A | 10 | 13.00 | 0.00 | 0/10 | 1.00 |
| cristal_A | PPO (E4) | 10 | 6.60 | 0.20 | 0/10 | 0.97 |
| cristal_A | agente sin KB | 10 | 4.80 | 0.00 | 0/10 | 0.99 |
| cristal_A | agente con KB previa | 10 | 4.10 | 0.00 | 0/10 | 1.00 |
| firered_A | azar | 10 | 2.30 | 0.00 | 0/10 | 0.92 |
| firered_A | siempre A | 10 | 1.00 | 0.00 | 0/10 | 0.44 |
| firered_A | PPO (E4) | 10 | 6.10 | 0.00 | 0/10 | 0.81 |
| firered_A | agente sin KB | 10 | 3.10 | 0.00 | 0/10 | 0.87 |
| firered_A | agente con KB previa | 10 | 2.00 | 0.00 | 0/10 | 0.92 |
| emerald_A | azar | 10 | 4.80 | 0.00 | 0/10 | 0.98 |
| emerald_A | siempre A | 10 | 3.70 | 0.00 | 0/10 | 0.99 |
| emerald_A | PPO (E4) | 10 | 6.10 | 0.00 | 0/10 | 0.98 |
| emerald_A | agente sin KB | 10 | 2.70 | 0.00 | 0/10 | 0.99 |
| emerald_A | agente con KB previa | 10 | 2.70 | 0.00 | 0/10 | 0.99 |
| platino_A | azar | 10 | 7.50 | 0.00 | 0/10 | 0.92 |
| platino_A | siempre A | 10 | 1.00 | 0.00 | 0/10 | 0.92 |
| platino_A | PPO (E4) | 10 | 9.10 | 0.00 | 0/10 | 0.95 |
| platino_A | agente sin KB | 10 | 1.70 | 0.00 | 0/10 | 0.98 |
| platino_A | agente con KB previa | 10 | 2.00 | 0.00 | 0/10 | 0.93 |

## Comparaciones pareadas del puntaje primario (punto×semilla)

| A → B | pares | B mejor | B peor | empates | p (signos) |
|---|---|---|---|---|---|
| azar → siempre A | 90 | 44 | 24 | 22 | 0.0205 |
| azar → PPO (E4) | 90 | 48 | 13 | 29 | 7.67e-06 |
| azar → agente sin KB | 90 | 26 | 26 | 38 | 1 |
| siempre A → agente sin KB | 90 | 20 | 44 | 26 | 0.00369 |
| PPO (E4) → agente sin KB | 90 | 9 | 49 | 32 | 8.96e-08 |
| agente sin KB → agente con KB previa | 90 | 18 | 27 | 45 | 0.233 |
| PPO (E4) → agente con KB previa | 90 | 7 | 53 | 30 | 7.67e-10 |
| siempre A → agente con KB previa | 90 | 20 | 45 | 25 | 0.00263 |

## Elo (duelos por episodio con el puntaje primario)

| agente | Elo |
|---|---|
| PPO (E4) | 1576 |
| siempre A | 1572 |
| azar | 1477 |
| agente sin KB | 1445 |
| agente con KB previa | 1430 |

Validación del detector de victoria por píxeles (barra rival vacía) contra la regla RAM en CP-B: coincide en 44/92 combates decididos.
