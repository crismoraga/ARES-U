# Transferencia pixel-only, tarea T1 (x1)

Fotogramas desde el encendido hasta los primeros pasos en el mundo (árbitro RAM). Fallo = presupuesto+1.
Presupuesto: GB/GBA 60,000, NDS 40,000 fotogramas.

## vacía vs loo

| juego | n | éxito vacía | éxito loo | mediana vacía | mediana loo | más rápido | % nada vacía | % nada loo | p MW | p Holm |
|---|---|---|---|---|---|---|---|---|---|---|
| rojo | 5 | 5/5 | 5/5 | 6,564 | 12,998 | 0/5 | 0.242 | 0.450 | 0.016 | 0.095 |
| cristal | 5 | 5/5 | 5/5 | 11,694 | 23,226 | 0/5 | 0.279 | 0.340 | 0.008 | 0.063 |
| firered | 5 | 5/5 | 4/5 | 14,930 | 40,458 | 0/5 | 0.208 | 0.363 | 0.032 | 0.156 |
| emerald | 5 | 5/5 | 1/5 | 32,368 | 60,001 | 0/5 | 0.205 | 0.154 | 0.031 | 0.156 |
| platino | 5 | 2/5 | 0/5 | 40,001 | 40,001 | 0/5 | 0.233 | 0.407 | 0.180 | 0.539 |
| heartgold | 5 | 5/5 | 1/5 | 13,972 | 40,001 | 0/5 | 0.228 | 0.155 | 0.010 | 0.068 |
| negro | 5 | 4/5 | 3/5 | 22,748 | 31,654 | 1/5 | 0.233 | 0.275 | 0.398 | 0.795 |
| negro2 | 5 | 4/5 | 3/5 | 27,296 | 31,398 | 1/5 | 0.138 | 0.180 | 0.398 | 0.795 |

Global (pares juego×semilla, n=40): más rápido en 2, más lento en 34; razón mediana de fotogramas 1.63; Wilcoxon p=0.000.

## vacía vs chain

| juego | n | éxito vacía | éxito chain | mediana vacía | mediana chain | más rápido | % nada vacía | % nada chain | p MW | p Holm |
|---|---|---|---|---|---|---|---|---|---|---|
| firered | 2 | 2/2 | 2/2 | 20,769 | 19,498 | 1/2 | 0.226 | 0.152 | 1.000 | 1.000 |
