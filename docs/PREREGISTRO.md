# Pre-registro de hipótesis y métricas

Cada hipótesis, métrica primaria y criterio de éxito se fijó **en el código antes de correr** el experimento
correspondiente (el desarrollo se hizo en un repositorio de trabajo; aquí se publica la versión final). Los criterios
están también escritos en la cabecera de cada script, que es la fuente de verdad.

| Experimento | Qué se fijó antes de correr | Dónde |
|---|---|---|
| E1 combate | familia H1–H4 (transferencia a Gen 2/3, IDs, DQN del curso, imitación), test pareado por permutación con Holm | `ares_u/battle/paired.py` |
| E5 combate | comparaciones C1–C6 (v1) y D1–D6 (v2, 2000 combates de test nuevos) | `scripts/ares_u_e5_battle.py` |
| E7 transferencia | política de transferencia elegida solo con GB/GBA y semillas 0–4; DS y semillas 5–9 como prueba | `docs/transfer_protocol.md` |
| E7 T2 | métrica primaria: casillas distintas | `scripts/pixel_transfer_t2.py` |
| E7 H9 | segunda vuelta más rápida que la primera | `scripts/pixel_transfer.py` (condición `lap2`) |
| T3 combate | métricas primarias por punto de control, comparaciones y Elo | `scripts/pixel_t3.py` (docstring) |
| T3 red ajustada | comparación antes/después en puntos vistos, no vistos y DS no vistos | `scripts/pixel_t3.py` (`ppo_ft`, `ppo_ft2`) |

Cambios posteriores a ver datos se marcan como *post hoc* y se evalúan solo en semillas nuevas (agente 0.5, semillas
10–19).
