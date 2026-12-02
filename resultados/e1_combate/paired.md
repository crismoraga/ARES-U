# E1 — análisis pareado a nivel de combate

Unidad: par de equipos (2 combates con asientos intercambiados), puntaje promediado entre semillas. Tests de permutación por cambio de signo (20 000 sorteos), IC 95% bootstrap sobre pares. Familia pre-registrada (Holm): oponente Greedy, splits gen2/gen3.

## Familia pre-registrada

| H | A | B | split | diff | IC 95% | p | p Holm |
|---|---|---|---|---|---|---|---|
| H1 | ppo | parity 0.5 | gen2 | +0.036 | [+0.015, +0.057] | 0.0005 | 0.0033 |
| H1 | ppo | parity 0.5 | gen3 | +0.036 | [+0.016, +0.056] | 0.0006 | 0.0033 |
| H2 | ppo | ppo_ids | gen2 | +0.011 | [+0.001, +0.022] | 0.0393 | 0.1574 |
| H2 | ppo | ppo_ids | gen3 | +0.008 | [-0.004, +0.020] | 0.2210 | 0.6630 |
| H3 | ppo | dqn | gen2 | +0.043 | [+0.024, +0.063] | <1e-4 | 0.0007 |
| H3 | ppo | dqn | gen3 | +0.059 | [+0.039, +0.079] | <1e-4 | 0.0004 |
| H4 | bc_ppo | ppo | gen2 | +0.001 | [-0.012, +0.015] | 0.8605 | 1.0000 |
| H4 | bc_ppo | ppo | gen3 | -0.002 | [-0.014, +0.009] | 0.7190 | 1.0000 |

## Puntaje contra greedy (media de pares [IC 95% pares]; semillas: IC t 95%)

| Método | gen1_train | gen1_heldout | gen2 | gen3 |
|---|---|---|---|---|
| bc | 0.494 [0.482, 0.507]; seeds [0.485, 0.504] | 0.498 [0.486, 0.509]; seeds [0.488, 0.507] | 0.496 [0.481, 0.511]; seeds [0.489, 0.503] | 0.505 [0.489, 0.521]; seeds [0.496, 0.514] |
| ppo | 0.551 [0.531, 0.573]; seeds [0.544, 0.559] | 0.555 [0.535, 0.575]; seeds [0.547, 0.563] | 0.536 [0.515, 0.557]; seeds [0.525, 0.548] | 0.536 [0.516, 0.556]; seeds [0.525, 0.546] |
| bc_ppo | 0.532 [0.513, 0.552]; seeds [0.523, 0.541] | 0.530 [0.515, 0.547]; seeds [0.519, 0.542] | 0.538 [0.519, 0.557]; seeds [0.527, 0.548] | 0.533 [0.514, 0.553]; seeds [0.525, 0.542] |
| ppo_ids | 0.538 [0.517, 0.559]; seeds [0.529, 0.547] | 0.557 [0.537, 0.578]; seeds [0.547, 0.567] | 0.525 [0.506, 0.544]; seeds [0.513, 0.537] | 0.528 [0.510, 0.547]; seeds [0.524, 0.531] |
| dqn | 0.523 [0.504, 0.542]; seeds [0.508, 0.538] | 0.523 [0.504, 0.542]; seeds [0.510, 0.536] | 0.493 [0.478, 0.509]; seeds [0.480, 0.507] | 0.477 [0.459, 0.495]; seeds [0.469, 0.484] |
| random (heurística) | 0.173 | 0.147 | 0.121 | 0.161 |
| greedy (heurística) | 0.500 | 0.500 | 0.500 | 0.500 |
| prior (heurística) | 0.521 | 0.504 | 0.498 | 0.468 |

## Puntaje contra prior (media de pares [IC 95% pares]; semillas: IC t 95%)

| Método | gen1_train | gen1_heldout | gen2 | gen3 |
|---|---|---|---|---|
| bc | 0.494 [0.472, 0.515]; seeds [0.482, 0.507] | 0.501 [0.480, 0.523]; seeds [0.496, 0.507] | 0.510 [0.490, 0.530]; seeds [0.500, 0.520] | 0.522 [0.500, 0.544]; seeds [0.520, 0.525] |
| ppo | 0.554 [0.534, 0.574]; seeds [0.545, 0.562] | 0.565 [0.543, 0.587]; seeds [0.551, 0.578] | 0.530 [0.510, 0.551]; seeds [0.518, 0.542] | 0.550 [0.529, 0.572]; seeds [0.539, 0.562] |
| bc_ppo | 0.547 [0.526, 0.569]; seeds [0.536, 0.559] | 0.541 [0.520, 0.562]; seeds [0.520, 0.563] | 0.538 [0.518, 0.559]; seeds [0.527, 0.548] | 0.551 [0.529, 0.572]; seeds [0.539, 0.562] |
| ppo_ids | 0.548 [0.526, 0.570]; seeds [0.530, 0.566] | 0.559 [0.536, 0.583]; seeds [0.547, 0.572] | 0.529 [0.507, 0.551]; seeds [0.511, 0.547] | 0.547 [0.525, 0.570]; seeds [0.536, 0.558] |
| dqn | 0.537 [0.520, 0.554]; seeds [0.527, 0.548] | 0.538 [0.520, 0.555]; seeds [0.529, 0.547] | 0.494 [0.477, 0.511]; seeds [0.479, 0.509] | 0.489 [0.470, 0.507]; seeds [0.479, 0.499] |
| random (heurística) | 0.173 | 0.168 | 0.170 | 0.207 |
| greedy (heurística) | 0.479 | 0.496 | 0.502 | 0.532 |
| prior (heurística) | 0.500 | 0.500 | 0.500 | 0.500 |

## Puntaje contra random (media de pares [IC 95% pares]; semillas: IC t 95%)

| Método | gen1_train | gen1_heldout | gen2 | gen3 |
|---|---|---|---|---|
| bc | 0.844 [0.823, 0.864]; seeds [0.833, 0.855] | 0.848 [0.826, 0.869]; seeds [0.840, 0.857] | 0.841 [0.819, 0.863]; seeds [0.827, 0.854] | 0.816 [0.794, 0.838]; seeds [0.802, 0.831] |
| ppo | 0.875 [0.857, 0.892]; seeds [0.860, 0.890] | 0.869 [0.851, 0.887]; seeds [0.859, 0.878] | 0.841 [0.821, 0.861]; seeds [0.821, 0.861] | 0.825 [0.803, 0.847]; seeds [0.809, 0.840] |
| bc_ppo | 0.861 [0.843, 0.879]; seeds [0.850, 0.872] | 0.865 [0.846, 0.884]; seeds [0.856, 0.875] | 0.843 [0.823, 0.864]; seeds [0.831, 0.856] | 0.833 [0.812, 0.853]; seeds [0.821, 0.845] |
| ppo_ids | 0.869 [0.850, 0.888]; seeds [0.857, 0.882] | 0.870 [0.850, 0.889]; seeds [0.861, 0.878] | 0.847 [0.827, 0.867]; seeds [0.828, 0.866] | 0.839 [0.818, 0.860]; seeds [0.828, 0.850] |
| dqn | 0.840 [0.819, 0.861]; seeds [0.831, 0.849] | 0.844 [0.825, 0.864]; seeds [0.826, 0.863] | 0.798 [0.778, 0.819]; seeds [0.779, 0.818] | 0.793 [0.774, 0.813]; seeds [0.776, 0.811] |
| random (heurística) | 0.508 | 0.516 | 0.493 | 0.506 |
| greedy (heurística) | 0.848 | 0.848 | 0.843 | 0.814 |
| prior (heurística) | 0.828 | 0.818 | 0.827 | 0.817 |

## Brecha de generalización (gen1_train - split)

| Método | oponente | split | brecha | IC 95% | p |
|---|---|---|---|---|---|
| bc | greedy | gen1_heldout | -0.003 | [-0.020, +0.014] | 0.7321 |
| bc | greedy | gen2 | -0.002 | [-0.021, +0.018] | 0.8776 |
| bc | greedy | gen3 | -0.010 | [-0.031, +0.010] | 0.3231 |
| bc | prior | gen1_heldout | -0.007 | [-0.038, +0.023] | 0.6443 |
| bc | prior | gen2 | -0.016 | [-0.046, +0.013] | 0.2899 |
| bc | prior | gen3 | -0.028 | [-0.060, +0.002] | 0.0828 |
| ppo | greedy | gen1_heldout | -0.003 | [-0.032, +0.025] | 0.8282 |
| ppo | greedy | gen2 | +0.015 | [-0.014, +0.045] | 0.3391 |
| ppo | greedy | gen3 | +0.016 | [-0.013, +0.045] | 0.3049 |
| ppo | prior | gen1_heldout | -0.011 | [-0.041, +0.018] | 0.4911 |
| ppo | prior | gen2 | +0.023 | [-0.005, +0.051] | 0.1076 |
| ppo | prior | gen3 | +0.003 | [-0.026, +0.033] | 0.8366 |
| bc_ppo | greedy | gen1_heldout | +0.002 | [-0.024, +0.027] | 0.9200 |
| bc_ppo | greedy | gen2 | -0.006 | [-0.033, +0.022] | 0.6967 |
| bc_ppo | greedy | gen3 | -0.001 | [-0.029, +0.026] | 0.9404 |
| bc_ppo | prior | gen1_heldout | +0.006 | [-0.024, +0.036] | 0.7087 |
| bc_ppo | prior | gen2 | +0.010 | [-0.021, +0.039] | 0.5185 |
| bc_ppo | prior | gen3 | -0.003 | [-0.033, +0.027] | 0.8408 |
| ppo_ids | greedy | gen1_heldout | -0.019 | [-0.049, +0.010] | 0.2130 |
| ppo_ids | greedy | gen2 | +0.013 | [-0.014, +0.042] | 0.3863 |
| ppo_ids | greedy | gen3 | +0.010 | [-0.018, +0.039] | 0.4875 |
| ppo_ids | prior | gen1_heldout | -0.012 | [-0.044, +0.020] | 0.4927 |
| ppo_ids | prior | gen2 | +0.019 | [-0.013, +0.049] | 0.2308 |
| ppo_ids | prior | gen3 | +0.001 | [-0.030, +0.032] | 0.9618 |
| dqn | greedy | gen1_heldout | +0.000 | [-0.027, +0.028] | 1.0000 |
| dqn | greedy | gen2 | +0.030 | [+0.005, +0.054] | 0.0198 |
| dqn | greedy | gen3 | +0.046 | [+0.021, +0.073] | 0.0008 |
| dqn | prior | gen1_heldout | -0.000 | [-0.025, +0.024] | 0.9854 |
| dqn | prior | gen2 | +0.043 | [+0.020, +0.067] | 0.0006 |
| dqn | prior | gen3 | +0.048 | [+0.024, +0.074] | 0.0006 |

## Contrastes exploratorios (p sin ajustar)

| A | B | split | oponente | diff | IC 95% | p |
|---|---|---|---|---|---|---|
| bc | ppo | gen1_train | greedy | -0.057 | [-0.077, -0.037] | <1e-4 |
| bc | ppo | gen1_train | prior | -0.059 | [-0.083, -0.037] | <1e-4 |
| bc | ppo | gen1_heldout | greedy | -0.057 | [-0.077, -0.038] | <1e-4 |
| bc | ppo | gen1_heldout | prior | -0.063 | [-0.088, -0.039] | <1e-4 |
| bc | ppo | gen2 | greedy | -0.040 | [-0.062, -0.020] | 0.0001 |
| bc | ppo | gen2 | prior | -0.020 | [-0.042, +0.002] | 0.0749 |
| bc | ppo | gen3 | greedy | -0.031 | [-0.051, -0.011] | 0.0028 |
| bc | ppo | gen3 | prior | -0.028 | [-0.050, -0.006] | 0.0121 |
| bc | bc_ppo | gen1_train | greedy | -0.038 | [-0.055, -0.020] | <1e-4 |
| bc | bc_ppo | gen1_train | prior | -0.053 | [-0.073, -0.034] | <1e-4 |
| bc | bc_ppo | gen1_heldout | greedy | -0.033 | [-0.050, -0.017] | 0.0002 |
| bc | bc_ppo | gen1_heldout | prior | -0.040 | [-0.062, -0.019] | 0.0003 |
| bc | bc_ppo | gen2 | greedy | -0.042 | [-0.060, -0.023] | <1e-4 |
| bc | bc_ppo | gen2 | prior | -0.028 | [-0.048, -0.009] | 0.0053 |
| bc | bc_ppo | gen3 | greedy | -0.028 | [-0.047, -0.011] | 0.0025 |
| bc | bc_ppo | gen3 | prior | -0.028 | [-0.046, -0.011] | 0.0016 |
| bc | ppo_ids | gen1_train | greedy | -0.044 | [-0.064, -0.024] | <1e-4 |
| bc | ppo_ids | gen1_train | prior | -0.054 | [-0.077, -0.031] | <1e-4 |
| bc | ppo_ids | gen1_heldout | greedy | -0.059 | [-0.081, -0.039] | <1e-4 |
| bc | ppo_ids | gen1_heldout | prior | -0.058 | [-0.082, -0.034] | <1e-4 |
| bc | ppo_ids | gen2 | greedy | -0.029 | [-0.049, -0.009] | 0.0063 |
| bc | ppo_ids | gen2 | prior | -0.019 | [-0.040, +0.002] | 0.0810 |
| bc | ppo_ids | gen3 | greedy | -0.023 | [-0.043, -0.004] | 0.0211 |
| bc | ppo_ids | gen3 | prior | -0.024 | [-0.045, -0.004] | 0.0155 |
| bc | dqn | gen1_train | greedy | -0.029 | [-0.049, -0.010] | 0.0040 |
| bc | dqn | gen1_train | prior | -0.043 | [-0.070, -0.018] | 0.0011 |
| bc | dqn | gen1_heldout | greedy | -0.025 | [-0.045, -0.005] | 0.0159 |
| bc | dqn | gen1_heldout | prior | -0.036 | [-0.062, -0.010] | 0.0084 |
| bc | dqn | gen2 | greedy | +0.003 | [-0.015, +0.020] | 0.7739 |
| bc | dqn | gen2 | prior | +0.016 | [-0.005, +0.038] | 0.1469 |
| bc | dqn | gen3 | greedy | +0.028 | [+0.007, +0.049] | 0.0085 |
| bc | dqn | gen3 | prior | +0.034 | [+0.010, +0.057] | 0.0065 |
| ppo | ppo_ids | gen1_train | greedy | +0.013 | [+0.003, +0.023] | 0.0109 |
| ppo | ppo_ids | gen1_train | prior | +0.006 | [-0.005, +0.017] | 0.3115 |
| ppo | ppo_ids | gen1_heldout | greedy | -0.002 | [-0.015, +0.010] | 0.7569 |
| ppo | ppo_ids | gen1_heldout | prior | +0.005 | [-0.009, +0.020] | 0.4973 |
| ppo | ppo_ids | gen2 | greedy | +0.011 | [+0.001, +0.022] | 0.0393 |
| ppo | ppo_ids | gen2 | prior | +0.001 | [-0.011, +0.013] | 0.8724 |
| ppo | ppo_ids | gen3 | greedy | +0.008 | [-0.004, +0.020] | 0.2210 |
| ppo | ppo_ids | gen3 | prior | +0.003 | [-0.009, +0.016] | 0.6250 |
| bc_ppo | ppo | gen1_train | greedy | -0.019 | [-0.035, -0.003] | 0.0182 |
| bc_ppo | ppo | gen1_train | prior | -0.006 | [-0.022, +0.010] | 0.4596 |
| bc_ppo | ppo | gen1_heldout | greedy | -0.024 | [-0.040, -0.010] | 0.0010 |
| bc_ppo | ppo | gen1_heldout | prior | -0.023 | [-0.039, -0.008] | 0.0044 |
| bc_ppo | ppo | gen2 | greedy | +0.001 | [-0.012, +0.015] | 0.8605 |
| bc_ppo | ppo | gen2 | prior | +0.008 | [-0.006, +0.022] | 0.3013 |
| bc_ppo | ppo | gen3 | greedy | -0.002 | [-0.014, +0.009] | 0.7190 |
| bc_ppo | ppo | gen3 | prior | +0.000 | [-0.013, +0.014] | 0.9761 |
| bc_ppo | ppo_ids | gen1_train | greedy | -0.006 | [-0.022, +0.009] | 0.4577 |
| bc_ppo | ppo_ids | gen1_train | prior | -0.000 | [-0.016, +0.015] | 0.9776 |
| bc_ppo | ppo_ids | gen1_heldout | greedy | -0.027 | [-0.042, -0.012] | 0.0008 |
| bc_ppo | ppo_ids | gen1_heldout | prior | -0.018 | [-0.034, -0.002] | 0.0294 |
| bc_ppo | ppo_ids | gen2 | greedy | +0.013 | [+0.000, +0.026] | 0.0572 |
| bc_ppo | ppo_ids | gen2 | prior | +0.009 | [-0.003, +0.021] | 0.1452 |
| bc_ppo | ppo_ids | gen3 | greedy | +0.006 | [-0.005, +0.017] | 0.3325 |
| bc_ppo | ppo_ids | gen3 | prior | +0.004 | [-0.011, +0.019] | 0.6324 |
| bc_ppo | dqn | gen1_train | greedy | +0.009 | [-0.010, +0.027] | 0.3462 |
| bc_ppo | dqn | gen1_train | prior | +0.010 | [-0.012, +0.032] | 0.3754 |
| bc_ppo | dqn | gen1_heldout | greedy | +0.008 | [-0.015, +0.030] | 0.5271 |
| bc_ppo | dqn | gen1_heldout | prior | +0.004 | [-0.018, +0.025] | 0.7448 |
| bc_ppo | dqn | gen2 | greedy | +0.044 | [+0.025, +0.064] | <1e-4 |
| bc_ppo | dqn | gen2 | prior | +0.044 | [+0.024, +0.065] | <1e-4 |
| bc_ppo | dqn | gen3 | greedy | +0.056 | [+0.037, +0.077] | <1e-4 |
| bc_ppo | dqn | gen3 | prior | +0.062 | [+0.041, +0.083] | <1e-4 |
| dqn | ppo | gen1_train | greedy | -0.028 | [-0.046, -0.011] | 0.0023 |
| dqn | ppo | gen1_train | prior | -0.016 | [-0.036, +0.003] | 0.1053 |
| dqn | ppo | gen1_heldout | greedy | -0.032 | [-0.055, -0.010] | 0.0057 |
| dqn | ppo | gen1_heldout | prior | -0.027 | [-0.048, -0.006] | 0.0116 |
| dqn | ppo | gen2 | greedy | -0.043 | [-0.063, -0.024] | <1e-4 |
| dqn | ppo | gen2 | prior | -0.036 | [-0.058, -0.015] | 0.0014 |
| dqn | ppo | gen3 | greedy | -0.059 | [-0.079, -0.039] | <1e-4 |
| dqn | ppo | gen3 | prior | -0.061 | [-0.081, -0.042] | <1e-4 |
| dqn | ppo_ids | gen1_train | greedy | -0.015 | [-0.034, +0.004] | 0.1251 |
| dqn | ppo_ids | gen1_train | prior | -0.011 | [-0.033, +0.012] | 0.3666 |
| dqn | ppo_ids | gen1_heldout | greedy | -0.034 | [-0.058, -0.011] | 0.0042 |
| dqn | ppo_ids | gen1_heldout | prior | -0.022 | [-0.044, +0.000] | 0.0606 |
| dqn | ppo_ids | gen2 | greedy | -0.032 | [-0.052, -0.012] | 0.0021 |
| dqn | ppo_ids | gen2 | prior | -0.035 | [-0.057, -0.013] | 0.0017 |
| dqn | ppo_ids | gen3 | greedy | -0.051 | [-0.071, -0.032] | <1e-4 |
| dqn | ppo_ids | gen3 | prior | -0.058 | [-0.080, -0.037] | <1e-4 |
