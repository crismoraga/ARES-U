# Transferencia pixel-only, tarea T2 exploración (t2x)

Mismo estado inicial (fin de T1 vacía); propia = KB de T1 de este juego; cadena = esa KB + la KB de exploración acumulada en los juegos anteriores. Métrica primaria: casillas distintas (árbitro).

## tiles

| juego | n | mediana propia | mediana cadena | cadena mejor | peor | p MW | p Holm |
|---|---|---|---|---|---|---|---|
| cristal | 10 | 25 | 26 | 5 | 4 | 0.970 | 1.000 |
| firered | 10 | 24 | 26 | 4 | 6 | 0.570 | 1.000 |
| emerald | 8 | 53 | 48 | 3 | 5 | 0.958 | 1.000 |
| platino | 2 | 58 | 76 | 1 | 1 | 1.000 | 1.000 |
| heartgold | 10 | 36 | 42 | 7 | 3 | 0.212 | 1.000 |
| negro | 8 | 3 | 3 | 3 | 1 | 0.809 | 1.000 |
| negro2 | 7 | 19 | 14 | 2 | 4 | 0.403 | 1.000 |

Global (n=55 pares, sin Rojo que es igual en ambas): cadena mejor en 25, peor en 24; razón mediana (x+1) 1.00; Wilcoxon p=0.972.

## maps

| juego | n | mediana propia | mediana cadena | cadena mejor | peor | p MW | p Holm |
|---|---|---|---|---|---|---|---|
| cristal | 10 | 2 | 2 | 2 | 3 | 0.930 | 1.000 |
| firered | 10 | 1 | 1 | 0 | 1 | 0.583 | 1.000 |
| emerald | 8 | 4 | 4 | 2 | 1 | 0.648 | 1.000 |
| platino | 2 | 2 | 2 | 1 | 0 | 0.617 | 1.000 |
| heartgold | 10 | 1 | 2 | 2 | 2 | 0.613 | 1.000 |
| negro | 8 | 1 | 1 | 0 | 0 | nan | nan |
| negro2 | 7 | 1 | 1 | 0 | 0 | nan | nan |

Global (n=55 pares, sin Rojo que es igual en ambas): cadena mejor en 7, peor en 7; razón mediana (x+1) 1.00; Wilcoxon p=0.874.

