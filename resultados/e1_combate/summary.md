# ARES-Battle (E1): transferencia entre generaciones

Score = (victorias + empates/2) / N, con lados y equipos alternados. Métodos: media ± desv. estándar entre semillas [IC 95% bootstrap de la media]. Líneas base: score [IC 95% Wilson]. `gen1_train` = equipos nuevos de la distribución de entrenamiento; `gen1_heldout` = conjuntos de especies Gen1 nunca usados en entrenamiento; `gen2`/`gen3` = especies nunca vistas (zero-shot).

Presupuesto: Env steps = recorded decisions (training samples). Every RL method gets the same budget; bc_ppo spends its demonstration decisions out of that budget (demo + PPO = budget); bc uses only its demonstrations (no RL).

## Contra Random

| Agente | gen1_train | gen1_heldout | gen2 | gen3 |
|---|---|---|---|---|
| BC (imitación prior+Greedy) | 0.845 ± 0.013 [0.835, 0.855] | 0.851 ± 0.007 [0.846, 0.856] | 0.835 ± 0.008 [0.828, 0.841] | 0.820 ± 0.008 [0.813, 0.825] |
| PPO-Transformer (sin IDs) | 0.873 ± 0.005 [0.869, 0.876] | 0.877 ± 0.016 [0.864, 0.888] | 0.849 ± 0.024 [0.831, 0.868] | 0.833 ± 0.008 [0.827, 0.839] |
| BC → PPO (sin IDs) | 0.877 ± 0.011 [0.868, 0.885] | 0.879 ± 0.007 [0.875, 0.886] | 0.849 ± 0.010 [0.842, 0.856] | 0.824 ± 0.010 [0.816, 0.832] |
| PPO-Transformer + IDs | 0.867 ± 0.007 [0.861, 0.872] | 0.884 ± 0.009 [0.877, 0.892] | 0.846 ± 0.012 [0.837, 0.856] | 0.827 ± 0.005 [0.822, 0.831] |
| DQN-MLP | 0.840 ± 0.015 [0.829, 0.852] | 0.843 ± 0.014 [0.831, 0.853] | 0.795 ± 0.009 [0.787, 0.800] | 0.776 ± 0.019 [0.762, 0.790] |
| Random | 0.491 [0.447, 0.535] | 0.508 [0.464, 0.552] | 0.499 [0.455, 0.543] | 0.499 [0.455, 0.543] |
| Greedy | 0.858 [0.825, 0.886] | 0.843 [0.809, 0.872] | 0.844 [0.810, 0.873] | 0.849 [0.815, 0.878] |
| ARES prior | 0.831 [0.796, 0.861] | 0.864 [0.831, 0.891] | 0.820 [0.784, 0.851] | 0.794 [0.756, 0.827] |

## Contra Greedy

| Agente | gen1_train | gen1_heldout | gen2 | gen3 |
|---|---|---|---|---|
| BC (imitación prior+Greedy) | 0.494 ± 0.008 [0.489, 0.500] | 0.498 ± 0.007 [0.491, 0.502] | 0.496 ± 0.006 [0.491, 0.500] | 0.505 ± 0.007 [0.500, 0.511] |
| PPO-Transformer (sin IDs) | 0.551 ± 0.006 [0.547, 0.556] | 0.555 ± 0.006 [0.550, 0.560] | 0.536 ± 0.010 [0.529, 0.544] | 0.536 ± 0.008 [0.528, 0.541] |
| BC → PPO (sin IDs) | 0.532 ± 0.007 [0.526, 0.537] | 0.530 ± 0.009 [0.523, 0.538] | 0.538 ± 0.008 [0.533, 0.545] | 0.533 ± 0.007 [0.528, 0.539] |
| PPO-Transformer + IDs | 0.538 ± 0.007 [0.532, 0.543] | 0.557 ± 0.008 [0.550, 0.563] | 0.525 ± 0.010 [0.518, 0.533] | 0.528 ± 0.003 [0.525, 0.530] |
| DQN-MLP | 0.523 ± 0.012 [0.513, 0.533] | 0.523 ± 0.011 [0.514, 0.531] | 0.493 ± 0.011 [0.486, 0.502] | 0.477 ± 0.006 [0.472, 0.482] |
| Random | 0.154 [0.125, 0.188] | 0.157 [0.128, 0.191] | 0.172 [0.141, 0.208] | 0.188 [0.156, 0.225] |
| Greedy | 0.500 [0.456, 0.544] | 0.500 [0.456, 0.544] | 0.500 [0.456, 0.544] | 0.500 [0.456, 0.544] |
| ARES prior | 0.521 [0.477, 0.564] | 0.504 [0.460, 0.548] | 0.498 [0.454, 0.542] | 0.468 [0.425, 0.512] |

## Contra ARES prior

| Agente | gen1_train | gen1_heldout | gen2 | gen3 |
|---|---|---|---|---|
| BC (imitación prior+Greedy) | 0.494 ± 0.010 [0.488, 0.503] | 0.501 ± 0.005 [0.498, 0.505] | 0.510 ± 0.008 [0.504, 0.516] | 0.522 ± 0.002 [0.521, 0.524] |
| PPO-Transformer (sin IDs) | 0.554 ± 0.007 [0.549, 0.559] | 0.565 ± 0.011 [0.556, 0.574] | 0.530 ± 0.009 [0.523, 0.537] | 0.550 ± 0.009 [0.542, 0.555] |
| BC → PPO (sin IDs) | 0.547 ± 0.009 [0.542, 0.555] | 0.541 ± 0.017 [0.529, 0.555] | 0.538 ± 0.008 [0.531, 0.544] | 0.551 ± 0.009 [0.544, 0.558] |
| PPO-Transformer + IDs | 0.548 ± 0.014 [0.536, 0.557] | 0.559 ± 0.010 [0.554, 0.568] | 0.529 ± 0.015 [0.518, 0.540] | 0.547 ± 0.009 [0.541, 0.555] |
| DQN-MLP | 0.537 ± 0.009 [0.531, 0.545] | 0.538 ± 0.007 [0.532, 0.543] | 0.494 ± 0.012 [0.486, 0.504] | 0.489 ± 0.008 [0.482, 0.494] |
| Random | 0.193 [0.161, 0.230] | 0.162 [0.132, 0.197] | 0.180 [0.149, 0.216] | 0.194 [0.162, 0.231] |
| Greedy | 0.479 [0.436, 0.523] | 0.496 [0.452, 0.540] | 0.502 [0.458, 0.546] | 0.532 [0.488, 0.575] |
| ARES prior | 0.500 [0.456, 0.544] | 0.500 [0.456, 0.544] | 0.500 [0.456, 0.544] | 0.500 [0.456, 0.544] |

## Métricas anti-vicio (contra Greedy, media entre semillas)

| Agente | split | turnos | switch | panic switch | mov. inútil |
|---|---|---|---|---|---|
| BC (imitación prior+Greedy) | gen1_train | 9.4 | 0.012 | 0.000 | 0.009 |
| BC (imitación prior+Greedy) | gen1_heldout | 9.5 | 0.013 | 0.000 | 0.039 |
| BC (imitación prior+Greedy) | gen2 | 10.1 | 0.013 | 0.000 | 0.001 |
| BC (imitación prior+Greedy) | gen3 | 8.9 | 0.016 | 0.000 | 0.009 |
| PPO-Transformer (sin IDs) | gen1_train | 9.6 | 0.021 | 0.001 | 0.001 |
| PPO-Transformer (sin IDs) | gen1_heldout | 9.1 | 0.020 | 0.000 | 0.002 |
| PPO-Transformer (sin IDs) | gen2 | 10.5 | 0.019 | 0.001 | 0.000 |
| PPO-Transformer (sin IDs) | gen3 | 9.2 | 0.025 | 0.002 | 0.002 |
| BC → PPO (sin IDs) | gen1_train | 9.5 | 0.012 | 0.000 | 0.004 |
| BC → PPO (sin IDs) | gen1_heldout | 9.2 | 0.013 | 0.002 | 0.008 |
| BC → PPO (sin IDs) | gen2 | 10.5 | 0.010 | 0.000 | 0.000 |
| BC → PPO (sin IDs) | gen3 | 9.1 | 0.014 | 0.000 | 0.005 |
| PPO-Transformer + IDs | gen1_train | 9.5 | 0.014 | 0.001 | 0.002 |
| PPO-Transformer + IDs | gen1_heldout | 9.1 | 0.011 | 0.001 | 0.006 |
| PPO-Transformer + IDs | gen2 | 10.4 | 0.011 | 0.001 | 0.000 |
| PPO-Transformer + IDs | gen3 | 9.2 | 0.021 | 0.009 | 0.006 |
| DQN-MLP | gen1_train | 10.7 | 0.101 | 0.032 | 0.013 |
| DQN-MLP | gen1_heldout | 10.6 | 0.087 | 0.022 | 0.021 |
| DQN-MLP | gen2 | 11.7 | 0.096 | 0.028 | 0.002 |
| DQN-MLP | gen3 | 10.4 | 0.113 | 0.039 | 0.013 |
| Random | gen1_train | 12.5 | 0.220 | 0.064 | 0.026 |
| Random | gen1_heldout | 12.8 | 0.207 | 0.057 | 0.039 |
| Random | gen2 | 13.3 | 0.212 | 0.058 | 0.016 |
| Random | gen3 | 12.2 | 0.210 | 0.059 | 0.035 |
| Greedy | gen1_train | 9.2 | 0.000 | 0.000 | 0.011 |
| Greedy | gen1_heldout | 9.3 | 0.000 | 0.000 | 0.049 |
| Greedy | gen2 | 9.6 | 0.000 | 0.000 | 0.002 |
| Greedy | gen3 | 8.5 | 0.000 | 0.000 | 0.011 |
| ARES prior | gen1_train | 9.6 | 0.072 | 0.001 | 0.000 |
| ARES prior | gen1_heldout | 9.5 | 0.070 | 0.000 | 0.010 |
| ARES prior | gen2 | 10.4 | 0.061 | 0.001 | 0.000 |
| ARES prior | gen3 | 8.9 | 0.074 | 0.001 | 0.005 |

## Brecha de generalización (score(gen1_train) − score(split), por semilla)

| Agente | rival | gen1_heldout | gen2 | gen3 |
|---|---|---|---|---|
| BC (imitación prior+Greedy) | greedy | -0.003 ± 0.013 | -0.002 ± 0.009 | -0.010 ± 0.014 |
| BC (imitación prior+Greedy) | prior | -0.007 ± 0.012 | -0.016 ± 0.014 | -0.028 ± 0.010 |
| PPO-Transformer (sin IDs) | greedy | -0.003 ± 0.007 | +0.015 ± 0.011 | +0.016 ± 0.011 |
| PPO-Transformer (sin IDs) | prior | -0.011 ± 0.010 | +0.023 ± 0.006 | +0.003 ± 0.015 |
| BC → PPO (sin IDs) | greedy | +0.002 ± 0.008 | -0.006 ± 0.007 | -0.001 ± 0.009 |
| BC → PPO (sin IDs) | prior | +0.006 ± 0.011 | +0.010 ± 0.007 | -0.003 ± 0.017 |
| PPO-Transformer + IDs | greedy | -0.019 ± 0.004 | +0.013 ± 0.011 | +0.010 ± 0.007 |
| PPO-Transformer + IDs | prior | -0.012 ± 0.010 | +0.019 ± 0.009 | +0.001 ± 0.022 |
| DQN-MLP | greedy | +0.000 ± 0.019 | +0.030 ± 0.018 | +0.046 ± 0.007 |
| DQN-MLP | prior | -0.000 ± 0.011 | +0.043 ± 0.013 | +0.048 ± 0.012 |
| Random | greedy | -0.003 ± 0.000 | -0.018 ± 0.000 | -0.034 ± 0.000 |
| Random | prior | +0.031 ± 0.000 | +0.013 ± 0.000 | -0.001 ± 0.000 |
| Greedy | prior | -0.017 ± 0.000 | -0.023 ± 0.000 | -0.053 ± 0.000 |
| ARES prior | greedy | +0.017 ± 0.000 | +0.023 ± 0.000 | +0.053 ± 0.000 |

## Contrastes planificados (Mann-Whitney U bilateral sobre scores por semilla; Holm dentro de cada familia split/rival)

| A | B | split | rival | media A | media B | A−B | A (efecto) | p | p Holm |
|---|---|---|---|---|---|---|---|---|---|
| bc_ppo | ppo | gen1_train | greedy | 0.532 | 0.551 | -0.019 | 0.00 | 0.0079 | 0.0317 |
| ppo | ppo_ids | gen1_train | greedy | 0.551 | 0.538 | +0.013 | 0.98 | 0.0160 | 0.0358 |
| ppo | dqn | gen1_train | greedy | 0.551 | 0.523 | +0.028 | 1.00 | 0.0119 | 0.0358 |
| bc_ppo | bc | gen1_train | greedy | 0.532 | 0.494 | +0.038 | 1.00 | 0.0119 | 0.0358 |
| bc_ppo | ppo | gen1_train | prior | 0.547 | 0.554 | -0.006 | 0.24 | 0.2222 | 0.4444 |
| ppo | ppo_ids | gen1_train | prior | 0.554 | 0.548 | +0.006 | 0.56 | 0.8413 | 0.8413 |
| ppo | dqn | gen1_train | prior | 0.554 | 0.537 | +0.016 | 0.94 | 0.0278 | 0.0834 |
| bc_ppo | bc | gen1_train | prior | 0.547 | 0.494 | +0.053 | 1.00 | 0.0079 | 0.0317 |
| bc_ppo | ppo | gen1_heldout | greedy | 0.530 | 0.555 | -0.024 | 0.00 | 0.0119 | 0.0350 |
| ppo | ppo_ids | gen1_heldout | greedy | 0.555 | 0.557 | -0.002 | 0.44 | 0.8325 | 0.8325 |
| ppo | dqn | gen1_heldout | greedy | 0.555 | 0.523 | +0.032 | 1.00 | 0.0117 | 0.0350 |
| bc_ppo | bc | gen1_heldout | greedy | 0.530 | 0.498 | +0.033 | 1.00 | 0.0079 | 0.0317 |
| bc_ppo | ppo | gen1_heldout | prior | 0.541 | 0.565 | -0.023 | 0.16 | 0.0952 | 0.1905 |
| ppo | ppo_ids | gen1_heldout | prior | 0.565 | 0.559 | +0.005 | 0.68 | 0.4020 | 0.4020 |
| ppo | dqn | gen1_heldout | prior | 0.565 | 0.538 | +0.027 | 1.00 | 0.0119 | 0.0358 |
| bc_ppo | bc | gen1_heldout | prior | 0.541 | 0.501 | +0.040 | 1.00 | 0.0079 | 0.0317 |
| bc_ppo | ppo | gen2 | greedy | 0.538 | 0.536 | +0.001 | 0.52 | 1.0000 | 1.0000 |
| ppo | ppo_ids | gen2 | greedy | 0.536 | 0.525 | +0.011 | 0.80 | 0.1508 | 0.3016 |
| ppo | dqn | gen2 | greedy | 0.536 | 0.493 | +0.043 | 1.00 | 0.0079 | 0.0317 |
| bc_ppo | bc | gen2 | greedy | 0.538 | 0.496 | +0.042 | 1.00 | 0.0117 | 0.0350 |
| bc_ppo | ppo | gen2 | prior | 0.538 | 0.530 | +0.008 | 0.72 | 0.2933 | 0.5867 |
| ppo | ppo_ids | gen2 | prior | 0.530 | 0.529 | +0.001 | 0.44 | 0.8413 | 0.8413 |
| ppo | dqn | gen2 | prior | 0.530 | 0.494 | +0.036 | 1.00 | 0.0079 | 0.0317 |
| bc_ppo | bc | gen2 | prior | 0.538 | 0.510 | +0.028 | 1.00 | 0.0079 | 0.0317 |
| bc_ppo | ppo | gen3 | greedy | 0.533 | 0.536 | -0.002 | 0.38 | 0.5993 | 0.5993 |
| ppo | ppo_ids | gen3 | greedy | 0.536 | 0.528 | +0.008 | 0.80 | 0.1508 | 0.3016 |
| ppo | dqn | gen3 | greedy | 0.536 | 0.477 | +0.059 | 1.00 | 0.0079 | 0.0317 |
| bc_ppo | bc | gen3 | greedy | 0.533 | 0.505 | +0.028 | 1.00 | 0.0119 | 0.0358 |
| bc_ppo | ppo | gen3 | prior | 0.551 | 0.550 | +0.000 | 0.52 | 1.0000 | 1.0000 |
| ppo | ppo_ids | gen3 | prior | 0.550 | 0.547 | +0.003 | 0.64 | 0.5284 | 1.0000 |
| ppo | dqn | gen3 | prior | 0.550 | 0.489 | +0.061 | 1.00 | 0.0119 | 0.0436 |
| bc_ppo | bc | gen3 | prior | 0.551 | 0.522 | +0.028 | 1.00 | 0.0109 | 0.0436 |

Con 5 vs 5 semillas el menor p alcanzable es 0.0079; todas las comparaciones por pares (exploratorias) están en `summary.json` → `tests_all`.

## Paridad con el rival (t de una muestra sobre semillas vs 0.5; Holm entre splits)

| Agente | rival | gen1_train | gen1_heldout | gen2 | gen3 |
|---|---|---|---|---|---|
| BC (imitación prior+Greedy) | greedy | 0.494 (p=0.6819) | 0.498 (p=0.6819) | 0.496 (p=0.6819) | 0.505 (p=0.6819) |
| BC (imitación prior+Greedy) | prior | 0.494 (p=0.5376) | 0.501 (p=0.5376) | 0.510 (p=0.1620) | 0.522 (p=0.0001) |
| PPO-Transformer (sin IDs) | greedy | 0.551 (p=0.0002) | 0.555 (p=0.0002) | 0.536 (p=0.0014) | 0.536 (p=0.0014) |
| PPO-Transformer (sin IDs) | prior | 0.554 (p=0.0002) | 0.565 (p=0.0006) | 0.530 (p=0.0020) | 0.550 (p=0.0006) |
| BC → PPO (sin IDs) | greedy | 0.532 (p=0.0017) | 0.530 (p=0.0019) | 0.538 (p=0.0017) | 0.533 (p=0.0017) |
| BC → PPO (sin IDs) | prior | 0.547 (p=0.0010) | 0.541 (p=0.0057) | 0.538 (p=0.0011) | 0.551 (p=0.0010) |
| PPO-Transformer + IDs | greedy | 0.538 (p=0.0006) | 0.557 (p=0.0003) | 0.525 (p=0.0049) | 0.528 (p=0.0001) |
| PPO-Transformer + IDs | prior | 0.548 (p=0.0035) | 0.559 (p=0.0008) | 0.529 (p=0.0117) | 0.547 (p=0.0009) |
| DQN-MLP | greedy | 0.523 (p=0.0277) | 0.523 (p=0.0255) | 0.493 (p=0.2387) | 0.477 (p=0.0043) |
| DQN-MLP | prior | 0.537 (p=0.0019) | 0.538 (p=0.0013) | 0.494 (p=0.3126) | 0.489 (p=0.0665) |

## Presupuesto, tiempo de pared y hardware

| Método | semillas | pasos totales | demos | pasos RL | pared media (s) | learner (s) | espera rollout (s) | device |
|---|---|---|---|---|---|---|---|---|
| BC (imitación prior+Greedy) | 5 | 306570 | 306570 | 0 | 85 | 0 | 0 | dml |
| PPO-Transformer (sin IDs) | 5 | 6020968 | 0 | 6020968 | 921 | 564 | 329 | dml |
| BC → PPO (sin IDs) (BC compartido con `bc`) | 5 | 6014401 | 306570 | 5707831 | 1134 | 746 | 355 | dml |
| PPO-Transformer + IDs | 5 | 6019590 | 0 | 6019590 | 1091 | 769 | 291 | dml |
| DQN-MLP | 5 | 6004884 | 0 | 6004884 | 565 | 521 | 29 | dml |

Plataforma: Windows-11-10.0.26200-SP0; CPU: AMD64 Family 25 Model 33 Stepping 2, AuthenticAMD; Python 3.12.3.
