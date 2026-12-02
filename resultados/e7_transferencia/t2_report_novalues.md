# Transferencia pixel-only, tarea T2 exploración (t2x)

Mismo estado inicial (fin de T1 vacía); propia = KB de T1 de este juego; cadena = esa KB + la KB de exploración acumulada en los juegos anteriores. Métrica primaria: casillas distintas (árbitro).

## tiles

| juego | n | mediana propia | mediana cadena | cadena mejor | peor | p MW | p Holm |
|---|---|---|---|---|---|---|---|
| cristal | 10 | 25 | 24 | 5 | 5 | 0.676 | 1.000 |
| firered | 10 | 24 | 23 | 3 | 7 | 0.622 | 1.000 |
| emerald | 8 | 53 | 46 | 5 | 3 | 0.833 | 1.000 |
| platino | 2 | 58 | 102 | 2 | 0 | 0.333 | 1.000 |
| heartgold | 10 | 36 | 39 | 5 | 4 | 0.494 | 1.000 |
| negro | 8 | 3 | 3 | 2 | 2 | 0.365 | 1.000 |
| negro2 | 7 | 19 | 11 | 0 | 7 | 0.158 | 1.000 |

Global (n=55 pares, sin Rojo que es igual en ambas): cadena mejor en 22, peor en 28; razón mediana (x+1) 0.97; Wilcoxon p=0.393.

## maps

| juego | n | mediana propia | mediana cadena | cadena mejor | peor | p MW | p Holm |
|---|---|---|---|---|---|---|---|
| cristal | 10 | 2 | 2 | 1 | 0 | 0.651 | 1.000 |
| firered | 10 | 1 | 1 | 4 | 2 | 0.366 | 1.000 |
| emerald | 8 | 4 | 4 | 2 | 0 | 0.295 | 1.000 |
| platino | 2 | 2 | 2 | 2 | 0 | 0.414 | 1.000 |
| heartgold | 10 | 1 | 1 | 2 | 4 | 0.322 | 1.000 |
| negro | 8 | 1 | 1 | 0 | 0 | nan | nan |
| negro2 | 7 | 1 | 1 | 0 | 0 | nan | nan |

Global (n=55 pares, sin Rojo que es igual en ambas): cadena mejor en 11, peor en 6; razón mediana (x+1) 1.00; Wilcoxon p=0.614.

