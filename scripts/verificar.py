"""Verificación del proyecto en un equipo nuevo: entorno, binarios, ROMs y una repetición exacta de un resultado.

    .venv\\Scripts\\python.exe scripts\\verificar.py            # chequeos + repetición exacta (Rojo, ~1 minuto)
    .venv\\Scripts\\python.exe scripts\\verificar.py --rapido   # solo chequeos, sin emulación

La repetición exacta corre el agente solo-píxeles en Pokémon Rojo (semilla 0, sin conocimiento previo) y comprueba
que llega al mundo en el mismo fotograma registrado en el experimento del informe (7.850). Los emuladores son
deterministas, así que el número debe coincidir exactamente.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

# sha256 de las ROMs usadas en el informe (versiones exactas; no se distribuyen)
ROM_SHA256 = {
    "rojo": "a756cf7ad888aa46de4b9699a177a0edf1775e59eb6330014c6f5c139be9c45d",
    "cristal": "4aacb5b3ac7a741d99f507e7c31393c015dea26a3ce8876021c50e7c761c1141",
    "firered": "3d0c79f1627022e18765766f6cb5ea067f6b5bf7dca115552189ad65a5c3a8ac",
    "emerald": "a9dec84dfe7f62ab2220bafaef7479da0929d066ece16a6885f6226db19085af",
    "platino": "b420059bb0b982e7ddcc9d33f21b85547e443f77f6424ff0ff7522d386d05fab",
    "heartgold": "9e0f7a1a4a18d9015936678722ce081d08b6a5d882fd648e89b624307f8f9e19",
    "negro": "74f4f596a7a092fc8133070b5b26f87e3a3d48a3fe2c0c8e34d1b19c7f39359b",
    "negro2": "f815ba136d1046d046fcedaf31ee754fd206692a757f72aacf386fc04d6230ad",
}
EXPECTED_ROJO_T1 = 7850  # artifacts x2: empty, rojo, semilla 0 (ver resultados/e7_transferencia/t1_por_partida.csv)

OK, BAD, WARN = "[ OK ]", "[FALLA]", "[AVISO]"


def check(label: str, ok: bool, detail: str = "", warn: bool = False) -> bool:
    print(f"{OK if ok else (WARN if warn else BAD)} {label}{(': ' + detail) if detail else ''}")
    return ok


def main() -> int:
    ap = argparse.ArgumentParser(description="Verifica el entorno de ARES-U y repite un resultado exacto.")
    ap.add_argument("--rapido", action="store_true", help="solo chequeos, sin emulación")
    args = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    all_ok = True
    print("== Entorno ==")
    all_ok &= check("Python 3.12", sys.version_info[:2] == (3, 12), sys.version.split()[0])
    for mod in ("numpy", "scipy", "torch", "PIL", "matplotlib", "pygame"):
        try:
            importlib.import_module(mod)
            check(f"paquete {mod}", True)
        except ImportError as e:
            all_ok &= check(f"paquete {mod}", False, f"{e} -> ejecuta setup.bat")
    try:
        importlib.import_module("desmume")
        check("paquete py-desmume (Nintendo DS)", True)
    except ImportError:
        check("paquete py-desmume (Nintendo DS)", False, "solo necesario para los juegos de DS", warn=True)
    print("\n== Emulador (binarios precompilados de mGBA para Windows) ==")
    for dll in ("native/build_multi/ares_mgba_multi.dll", "native/build/ares_mgba.dll"):
        all_ok &= check(dll, (ROOT / dll).exists(), "" if (ROOT / dll).exists() else "falta; ver README (compilar)")

    print("\n== ROMs (no se distribuyen: usa tus copias y define ARES_ROM_DIR) ==")
    from ares_u.gal.games import GAMES, ROM_DIR

    print(f"       carpeta de ROMs: {ROM_DIR}")
    found = {}
    for key, sha in ROM_SHA256.items():
        rom = GAMES[key].rom
        if not rom.exists():
            check(f"{key:9s} {rom.name}", False, "no encontrada", warn=True)
            continue
        h = hashlib.sha256(rom.read_bytes()).hexdigest()
        found[key] = h == sha
        check(f"{key:9s} {rom.name}", h == sha, "versión exacta" if h == sha else "otra versión: los resultados pueden diferir",
              warn=h != sha)

    if args.rapido:
        print("\nChequeos listos (sin emulación).")
        return 0 if all_ok else 1
    print("\n== Repetición exacta de un resultado del informe ==")
    if not found.get("rojo"):
        print(f"{WARN} se omite: falta la ROM exacta de Pokémon Rojo")
        return 0 if all_ok else 1
    from ares_u.pixel.kb import KnowledgeBase
    from ares_u.pixel.tasks import run_t1

    print("       corriendo el agente en Pokémon Rojo (semilla 0, sin conocimiento previo)...")
    res = run_t1("rojo", KnowledgeBase.empty(), 0, 60_000, learn=True, transfer="bounded")
    got = res["frames_to_success"]
    all_ok &= check("llega al mundo en el mismo fotograma registrado", got == EXPECTED_ROJO_T1,
                    f"obtenido {got}, registrado {EXPECTED_ROJO_T1}")
    print("\nTodo correcto." if all_ok else "\nHay chequeos con falla (ver arriba).")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
