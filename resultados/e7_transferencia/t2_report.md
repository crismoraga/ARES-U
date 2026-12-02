# Transferencia pixel-only, tarea T2 exploración (t2x)

Mismo estado inicial (fin de T1 vacía); propia = KB de T1 de este juego; cadena = esa KB + la KB de exploración acumulada en los juegos anteriores. Métrica primaria: casillas distintas (árbitro).

## tiles

| juego | n | mediana propia | mediana cadena | cadena mejor | peor | p MW | p Holm |
|---|---|---|---|---|---|---|---|
| cristal | 10 | 25 | 19 | 4 | 6 | 0.343 | 1.000 |
| firered | 10 | 24 | 12 | 1 | 8 | 0.082 | 0.489 |
| emerald | 8 | 53 | 24 | 1 | 7 | 0.066 | 0.461 |
| platino | 2 | 58 | 71 | 2 | 0 | 0.333 | 1.000 |
| heartgold | 10 | 36 | 36 | 5 | 5 | 0.909 | 1.000 |
| negro | 8 | 3 | 3 | 1 | 3 | 0.629 | 1.000 |
| negro2 | 7 | 19 | 16 | 3 | 4 | 0.608 | 1.000 |

Global (n=55 pares, sin Rojo que es igual en ambas): cadena mejor en 17, peor en 33; razón mediana (x+1) 0.80; Wilcoxon p=0.019.

## maps

| juego | n | mediana propia | mediana cadena | cadena mejor | peor | p MW | p Holm |
|---|---|---|---|---|---|---|---|
| cristal | 10 | 2 | 2 | 1 | 3 | 0.398 | 1.000 |
| firered | 10 | 1 | 1 | 1 | 2 | 0.583 | 1.000 |
| emerald | 8 | 4 | 4 | 2 | 3 | 0.669 | 1.000 |
| platino | 2 | 2 | 2 | 1 | 0 | 0.617 | 1.000 |
| heartgold | 10 | 1 | 1 | 2 | 2 | 1.000 | 1.000 |
| negro | 8 | 1 | 1 | 0 | 0 | nan | nan |
| negro2 | 7 | 1 | 1 | 0 | 0 | nan | nan |

Global (n=55 pares, sin Rojo que es igual en ambas): cadena mejor en 7, peor en 10; razón mediana (x+1) 1.00; Wilcoxon p=0.317.

