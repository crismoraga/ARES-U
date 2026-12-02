# E4 — currículo generacional (Rojo → Cristal → Esmeralda → Platino → Negro)

Pantallas únicas por episodio de 512 pasos (media entre semillas). Puntaje normalizado = (R − aleatorio) / (desde cero − aleatorio): 0 = azar, 1 = entrenar ese juego desde cero con el mismo presupuesto, >1 = mejor que desde cero.

## Transferencia: encoder

| Tras etapa \ juego | Rojo | Cristal | Esmeralda | Platino | Negro | HeartGold | Negro 2 |
|---|---|---|---|---|---|---|---|
| 0 (Rojo) | 294 (1.24) | 102 (0.16) | - | - | - | - | - |
| 1 (Cristal) | 197 (0.41) | 153 (1.14) | 171 (0.27) | - | - | - | - |

## Transferencia: finetune

| Tras etapa \ juego | Rojo | Cristal | Esmeralda | Platino | Negro | HeartGold | Negro 2 |
|---|---|---|---|---|---|---|---|
| 0 (Rojo) | 266 (1.00) | 116 (0.42) | - | - | - | - | - |
| 1 (Cristal) | 235 (0.74) | 156 (1.19) | 217 (0.52) | - | - | - | - |
| 2 (Esmeralda) | 244 (0.81) | 146 (1.00) | 352 (1.28) | 224 (1.44) | - | - | - |
| 3 (Platino) | 244 (0.81) | 158 (1.25) | 271 (0.83) | 229 (1.55) | 89 (-1.69) | - | - |
| 4 (Negro) | 204 (0.48) | 141 (0.91) | 264 (0.79) | 216 (1.29) | 131 (4.26) | 204 (2.04) | 98 (0.88) |

