# E3 — un mismo agente de píxeles en ocho juegos

Métrica universal: pantallas únicas por episodio (firma gruesa de la pantalla). Celdas RAM (mapa, x, y) donde hay adaptador verificado. Media ± d.e. entre semillas [valores por semilla]; diferencias con IC 95% bootstrap jerárquico (semillas, luego episodios).

| Juego | Métrica | random | zero_shot | finetune | scratch | encoder |
|---|---|---|---|---|---|---|
| Rojo (GB, G1) | pantallas | 148.1 ± 3.8 [146, 152, 146] | 259.0 ± 3.6 [261, 261, 255] | 278.6 ± 5.7 [284, 273, 279] | 265.7 ± 24.3 [294, 254, 249] | 264.5 ± 3.0 [266, 266, 261] |
| Rojo (GB, G1) | celdas | 53.2 ± 0.1 [53, 53, 53] | 97.4 ± 7.1 [90, 104, 98] | 105.9 ± 10.6 [112, 112, 94] | 126.1 ± 24.2 [152, 105, 121] | 104.4 ± 3.7 [101, 108, 104] |
| Cristal (GBC, G2) | pantallas | 94.3 ± 6.3 [88, 100, 95] | 160.1 ± 11.1 [152, 173, 155] | 172.5 ± 20.0 [152, 173, 192] | 145.8 ± 13.7 [157, 131, 150] | 148.2 ± 14.3 [163, 135, 147] |
| Cristal (GBC, G2) | celdas | 23.0 ± 1.5 [21, 24, 24] | 48.3 ± 10.4 [47, 59, 39] | 49.7 ± 14.2 [34, 52, 63] | 42.5 ± 3.2 [46, 40, 41] | 39.5 ± 5.5 [36, 46, 37] |
| Platino (NDS, G4) | pantallas | 149.6 ± 3.6 [152, 145, 152] | 205.9 ± 4.6 [211, 205, 202] | 224.9 ± 3.6 [226, 228, 221] | 201.0 ± 8.8 [191, 208, 203] | 188.7 ± 14.7 [206, 179, 181] |
| HeartGold (NDS, G4) | pantallas | 150.8 ± 3.8 [148, 155, 149] | 208.6 ± 6.2 [206, 216, 204] | 228.9 ± 3.2 [227, 227, 233] | 177.0 ± 18.2 [198, 168, 166] | 178.2 ± 6.1 [185, 173, 177] |
| Negro (NDS, G5) | pantallas | 100.7 ± 3.0 [104, 101, 98] | 69.3 ± 20.5 [90, 50, 68] | 123.5 ± 5.6 [118, 129, 124] | 107.9 ± 6.2 [113, 110, 101] | 113.4 ± 1.5 [114, 112, 115] |
| Negro 2 (NDS, G5) | pantallas | 79.1 ± 5.6 [73, 81, 83] | 68.5 ± 18.9 [89, 65, 52] | 107.5 ± 3.7 [110, 103, 109] | 101.0 ± 0.3 [101, 101, 101] | 94.7 ± 6.5 [92, 102, 90] |

## Diferencias (IC 95% bootstrap jerárquico)

| Juego | Métrica | Contraste | Δ | IC 95% |
|---|---|---|---|---|
| Rojo (GB, G1) | screens | zero_shot-random | +110.9 | [+96.5, +125.1] |
| Rojo (GB, G1) | screens | finetune-scratch | +12.9 | [-14.4, +39.2] |
| Rojo (GB, G1) | screens | finetune-random | +130.5 | [+113.3, +147.5] |
| Rojo (GB, G1) | screens | scratch-random | +117.6 | [+91.8, +150.0] |
| Rojo (GB, G1) | screens | encoder-scratch | -1.2 | [-29.8, +24.0] |
| Rojo (GB, G1) | screens | encoder-finetune | -14.1 | [-31.9, +3.1] |
| Rojo (GB, G1) | cells | zero_shot-random | +44.2 | [+29.5, +58.9] |
| Rojo (GB, G1) | cells | finetune-scratch | -20.2 | [-48.8, +11.3] |
| Rojo (GB, G1) | cells | finetune-random | +52.7 | [+34.4, +71.4] |
| Rojo (GB, G1) | cells | scratch-random | +72.9 | [+48.6, +100.5] |
| Rojo (GB, G1) | cells | encoder-scratch | -21.7 | [-53.6, +7.9] |
| Rojo (GB, G1) | cells | encoder-finetune | -1.5 | [-22.9, +20.8] |
| Cristal (GBC, G2) | screens | zero_shot-random | +65.8 | [+54.6, +79.2] |
| Cristal (GBC, G2) | screens | finetune-scratch | +26.7 | [-2.7, +51.4] |
| Cristal (GBC, G2) | screens | finetune-random | +78.2 | [+62.1, +99.6] |
| Cristal (GBC, G2) | screens | scratch-random | +51.5 | [+30.8, +70.7] |
| Cristal (GBC, G2) | screens | encoder-scratch | +2.4 | [-7.7, +12.5] |
| Cristal (GBC, G2) | screens | encoder-finetune | -24.3 | [-52.4, +9.7] |
| Cristal (GBC, G2) | cells | zero_shot-random | +25.3 | [+14.5, +36.5] |
| Cristal (GBC, G2) | cells | finetune-scratch | +7.2 | [-11.1, +26.2] |
| Cristal (GBC, G2) | cells | finetune-random | +26.7 | [+13.4, +42.8] |
| Cristal (GBC, G2) | cells | scratch-random | +19.5 | [+13.3, +27.3] |
| Cristal (GBC, G2) | cells | encoder-scratch | -2.9 | [-13.0, +7.2] |
| Cristal (GBC, G2) | cells | encoder-finetune | -10.2 | [-28.1, +2.8] |
| Platino (NDS, G4) | screens | zero_shot-random | +56.3 | [+46.1, +67.5] |
| Platino (NDS, G4) | screens | finetune-scratch | +23.9 | [+9.4, +37.7] |
| Platino (NDS, G4) | screens | finetune-random | +75.3 | [+63.7, +86.4] |
| Platino (NDS, G4) | screens | scratch-random | +51.4 | [+35.9, +66.0] |
| Platino (NDS, G4) | screens | encoder-scratch | -12.3 | [-33.4, +13.8] |
| Platino (NDS, G4) | screens | encoder-finetune | -36.2 | [-51.8, -17.7] |
| HeartGold (NDS, G4) | screens | zero_shot-random | +57.8 | [+46.5, +69.8] |
| HeartGold (NDS, G4) | screens | finetune-scratch | +51.8 | [+30.1, +69.8] |
| HeartGold (NDS, G4) | screens | finetune-random | +78.0 | [+67.3, +87.9] |
| HeartGold (NDS, G4) | screens | scratch-random | +26.2 | [+7.2, +48.4] |
| HeartGold (NDS, G4) | screens | encoder-scratch | +1.1 | [-13.8, +15.2] |
| HeartGold (NDS, G4) | screens | encoder-finetune | -50.7 | [-61.0, -40.8] |
| Negro (NDS, G5) | screens | zero_shot-random | -31.4 | [-51.8, -12.6] |
| Negro (NDS, G5) | screens | finetune-scratch | +15.6 | [+3.7, +27.4] |
| Negro (NDS, G5) | screens | finetune-random | +22.8 | [+11.7, +34.1] |
| Negro (NDS, G5) | screens | scratch-random | +7.2 | [-5.0, +18.1] |
| Negro (NDS, G5) | screens | encoder-scratch | +5.5 | [-9.0, +21.1] |
| Negro (NDS, G5) | screens | encoder-finetune | -10.1 | [-23.2, +2.4] |
| Negro 2 (NDS, G5) | screens | zero_shot-random | -10.6 | [-32.7, +14.9] |
| Negro 2 (NDS, G5) | screens | finetune-scratch | +6.5 | [-3.1, +16.6] |
| Negro 2 (NDS, G5) | screens | finetune-random | +28.3 | [+16.5, +39.9] |
| Negro 2 (NDS, G5) | screens | scratch-random | +21.9 | [+12.0, +31.3] |
| Negro 2 (NDS, G5) | screens | encoder-scratch | -6.3 | [-15.4, +3.2] |
| Negro 2 (NDS, G5) | screens | encoder-finetune | -12.8 | [-25.1, +0.0] |

Validación de la métrica universal: Spearman ρ = 0.89 entre pantallas y celdas RAM (n = 240 episodios, p = 5.0e-82).
