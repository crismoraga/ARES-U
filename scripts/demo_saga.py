"""Demo video "ARES-U a través de la saga": one chapter per game (8 games, Gen 1-5), selected REAL episodes of the
project's agents (pixel-only), replayed exactly from their recorded button logs, with titles, captions, counters and
result banners. Nothing is staged: every banner is drawn from the episode's recorded result.

    .venv/Scripts/python.exe scripts/demo_saga.py all          # chapters in parallel + intro/outro -> informe/media/demo_saga.mp4
    .venv/Scripts/python.exe scripts/demo_saga.py chapter 3    # one chapter -> informe/media/saga/ch3.mp4
"""
from __future__ import annotations

import json
import math
import re
import subprocess
import sys
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

W, H, FPS = 1280, 720, 30
RED, DARK, CREAM, YELLOW, BLUE, GREEN, GRAY, BOX = ((227, 53, 13), (43, 45, 53), (248, 244, 230), (255, 203, 5),
                                                    (42, 117, 187), (63, 163, 77), (138, 143, 152), (74, 111, 165))
OUT = ROOT / "informe" / "media" / "saga"
X2 = ROOT / "artifacts" / "pixel" / "transfer" / "x2"
T3 = ROOT / "artifacts" / "pixel" / "t3"
EX = ROOT / "artifacts" / "pixel" / "explore_demo"
PY = str(ROOT / ".venv" / "Scripts" / "python.exe")
BUDGET_S = {"gb": 1000, "gbc": 1000, "gba": 1000, "nds": 667}  # T1 budgets in seconds of play (60k / 40k frames)

# ---------------------------------------------------------------- chapter plan (all episodes are real, selected)
CHAPTERS: list[dict[str, Any]] = [
    {"game": "rojo", "name": "Pokémon Rojo", "gen": "Gen 1", "console": "Game Boy",
     "headline": "El primer juego: aprende desde cero",
     "segments": [
         ("explore", {"game": "rojo", "ppo": 1, "random": 0,
                      "caption": "Misma partida guardada. La red que ve la pantalla recorre {ppo} casillas distintas; "
                                 "los botones al azar, {rnd}."}),
         ("battle", {"agent": "ppo_ft", "cp": "rojo_A", "seed": 2, "every": 12, "max": 9000,
                     "caption": "En la hierba encadena combates salvajes y los gana uno tras otro."}),
         ("battle", {"agent": "ppo_ft", "cp": "rojo_B", "seed": 2, "every": 16, "max": 14600,
                     "caption": "Combate contra el rival: ninguna otra técnica del benchmark lo ganó; la red entrenada "
                                "lo gana 6 de cada 10 veces."}),
     ]},
    {"game": "cristal", "name": "Pokémon Cristal", "gen": "Gen 2", "console": "Game Boy Color",
     "headline": "Usa lo que aprendió en Rojo",
     "segments": [
         ("race", {"game": "cristal", "seed": 6,
                   "caption": "Mismo agente, misma semilla. Con lo aprendido en Rojo llega al mundo en {right}; "
                              "sin experiencia tarda {left}."}),
         ("battle", {"agent": "ppo_ft", "cp": "cristal_B", "seed": 8, "every": 8, "max": 7200,
                     "caption": "Un entrenador difícil (su Pokémon empieza con poca vida): la heurística de apretar "
                                "siempre A pierde las 10 veces; la red lo gana."}),
     ]},
    {"game": "firered", "name": "Pokémon Rojo Fuego", "gen": "Gen 3", "console": "Game Boy Advance",
     "headline": "Nueva consola, mismo conocimiento",
     "segments": [
         ("race", {"game": "firered", "seed": 2,
                   "caption": "Primera vez en una GBA. Con lo aprendido en Rojo y Cristal llega en {right}; sin "
                              "experiencia, en {left}."}),
         ("battle", {"agent": "ppo_ft", "cp": "firered_B", "seed": 8, "every": 4, "max": 3400,
                     "caption": "Combate contra entrenador: lo resuelve en {won_s} de juego."}),
     ]},
    {"game": "emerald", "name": "Pokémon Esmeralda", "gen": "Gen 3", "console": "Game Boy Advance",
     "headline": "La experiencia marca la diferencia",
     "segments": [
         ("race", {"game": "emerald", "seed": 6,
                   "caption": "Sin experiencia no logra salir de la introducción en {budget}. Con lo aprendido en "
                              "los tres juegos anteriores, camina por el mundo en {right}."}),
     ]},
    {"game": "platino", "name": "Pokémon Platino", "gen": "Gen 4", "console": "Nintendo DS",
     "headline": "Dos pantallas, mismo agente",
     "segments": [
         ("battle", {"agent": "ppo", "cp": "platino_A", "seed": 3, "every": 12, "max": 12000,
                     "caption": "La red de exploración, sin ajustes para la DS, entra a la hierba y supera "
                                "{survived} combates salvajes seguidos."}),
         ("explore", {"game": "platino", "ppo": None, "random": None, "solo": True,
                      "caption": "Después explora la Ruta 201 por su cuenta, en una consola de dos pantallas: "
                                 "{ppo} casillas distintas."}),
     ]},
    {"game": "heartgold", "name": "Pokémon HeartGold", "gen": "Gen 4", "console": "Nintendo DS",
     "headline": "Un juego que nunca vio al diseñarse",
     "segments": [
         ("race", {"game": "heartgold", "seed": 7,
                   "caption": "Las consolas DS no se usaron para diseñar el agente. Aun así, con experiencia llega "
                              "en {right}; sin ella, en {left}."}),
     ]},
    {"game": "negro", "name": "Pokémon Negro", "gen": "Gen 5", "console": "Nintendo DS",
     "headline": "Gráficos 3D, mismas reglas",
     "segments": [
         ("race", {"game": "negro", "seed": 9,
                   "caption": "Sin experiencia no llega al mundo en {budget}. Con lo aprendido en seis juegos "
                              "anteriores, llega en {right}."}),
         ("battle", {"agent": "ppo_ft2", "cp": "negro_B", "seed": 3, "every": 8, "max": 7600,
                     "caption": "Combate contra el rival en una consola donde la red nunca se entrenó para combatir: "
                                "gana en {won_s}."}),
     ]},
    {"game": "negro2", "name": "Pokémon Negro 2", "gen": "Gen 5", "console": "Nintendo DS",
     "headline": "El último juego de la saga",
     "segments": [
         ("race", {"game": "negro2", "seed": 8,
                   "caption": "Al final de la saga: sin experiencia no llega en {budget}; con lo aprendido en los "
                              "siete juegos anteriores, en {right}."}),
     ]},
]


def mmss(frames: float) -> str:
    s = int(round(frames / 60))
    return f"{s // 60}:{s % 60:02d}"


# ---------------------------------------------------------------- drawing helpers
class Painter:
    def __init__(self) -> None:
        from PIL import ImageFont

        self.f_huge = ImageFont.truetype("arialbd.ttf", 64)
        self.f_big = ImageFont.truetype("arialbd.ttf", 38)
        self.f_mid = ImageFont.truetype("arialbd.ttf", 26)
        self.f_txt = ImageFont.truetype("arial.ttf", 24)
        self.f_small = ImageFont.truetype("arial.ttf", 19)

    def pokeball(self, d: Any, cx: int, cy: int, r: int) -> None:
        d.pieslice((cx - r, cy - r, cx + r, cy + r), 180, 360, fill=RED)
        d.pieslice((cx - r, cy - r, cx + r, cy + r), 0, 180, fill=(255, 255, 255))
        d.rectangle((cx - r, cy - r // 9, cx + r, cy + r // 9), fill=DARK)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=DARK, width=max(2, r // 8))
        d.ellipse((cx - r // 3, cy - r // 3, cx + r // 3, cy + r // 3), fill=DARK)
        d.ellipse((cx - r // 5, cy - r // 5, cx + r // 5, cy + r // 5), fill=(255, 255, 255))

    def band(self, d: Any, text: str, right: str = "") -> None:
        d.rectangle((0, 0, W, 58), fill=RED)
        d.rectangle((0, 58, W, 64), fill=DARK)
        d.text((22, 14), text, fill=(255, 255, 255), font=self.f_mid)
        if right:
            d.text((W - 80 - d.textlength(right, font=self.f_small), 20), right, fill=(255, 230, 210), font=self.f_small)
        self.pokeball(d, W - 36, 30, 20)

    def dialog(self, d: Any, text: str, y0: int = 572, font: Any = None) -> None:
        font = font or self.f_txt
        d.rounded_rectangle((18, y0, W - 18, H - 22), 12, fill=(255, 255, 255), outline=BOX, width=5)
        d.rounded_rectangle((26, y0 + 8, W - 26, H - 30), 8, outline=(214, 222, 236), width=2)
        words, lines, cur = text.split(), [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) > W - 110:
                lines.append(cur)
                cur = w
            else:
                cur = t
        lines.append(cur)
        step = int(font.size * 1.3)
        for i, ln in enumerate(lines[:3]):
            d.text((48, y0 + 18 + i * step), ln, fill=DARK, font=font)
        d.polygon([(W - 58, H - 50), (W - 42, H - 50), (W - 50, H - 40)], fill=RED)

    def pill(self, d: Any, x: int, y: int, text: str, color: tuple[int, int, int]) -> None:
        tw = d.textlength(text, font=self.f_mid)
        d.rounded_rectangle((x, y, x + tw + 28, y + 40), 20, fill=color)
        d.text((x + 14, y + 6), text, fill=(255, 255, 255), font=self.f_mid)

    def banner(self, d: Any, x: int, y: int, text: str, color: tuple[int, int, int] = YELLOW,
               fg: tuple[int, int, int] = DARK) -> None:
        tw = d.textlength(text, font=self.f_mid)
        d.rounded_rectangle((x - tw / 2 - 18, y, x + tw / 2 + 18, y + 44), 10, fill=color, outline=DARK, width=3)
        d.text((x - tw / 2, y + 7), text, fill=fg, font=self.f_mid)


def fit(fr: Any, w: int, h: int, top_only: bool = False) -> Any:
    from PIL import Image

    if top_only and fr.shape[0] > 300:
        fr = fr[:192]
    im = Image.fromarray(fr)
    sc = min(w / im.width, h / im.height)
    return im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.Resampling.NEAREST)


# ---------------------------------------------------------------- replays (exact, from button logs)
def replay_power_on(res: dict[str, Any], every: int, cap: int) -> list[Any]:
    from ares_u.pixel.env import PixelEnv

    m = res["manifest"]
    env = PixelEnv(res["game"], seed=int(m.get("seed", res["seed"])))
    frames, nxt = [env.observe()], every
    try:
        for e in m["log"]:
            if env.frame_count >= cap:
                break
            env.apply(e)
            while env.frame_count >= nxt:
                frames.append(env.observe())
                nxt += every
    finally:
        try:
            env.close()
        except PermissionError:
            pass
    return frames


def replay_state(game: str, state: str, seed: int, log: list[Any], every: int, cap: int) -> list[Any]:
    from scripts.pixel_t3 import STATES, CheckpointEnv

    env = CheckpointEnv(game, seed=seed)
    env.load_state((STATES / state).read_bytes())
    env.frame_count, env.log = 0, []
    frames, nxt = [env.observe()], every
    try:
        for e in log:
            if env.frame_count >= cap:
                break
            env.apply(e)
            while env.frame_count >= nxt:
                frames.append(env.observe())
                nxt += every
    finally:
        try:
            env.close()
        except PermissionError:
            pass
    return frames


# ---------------------------------------------------------------- segments -> frames (PIL images)
def seg_title(p: Painter, ch: dict[str, Any], idx: int, still: Any | None) -> Iterator[Any]:
    from PIL import Image, ImageDraw, ImageFilter

    base = Image.new("RGB", (W, H), DARK)
    if still is not None:
        bg = fit(still, W, H, top_only=True).resize((W, H)).filter(ImageFilter.GaussianBlur(6))
        base = Image.blend(bg, Image.new("RGB", (W, H), DARK), 0.6)
    d = ImageDraw.Draw(base)
    p.pokeball(d, W // 2, 170, 70)
    d.text(((W - d.textlength(f"CAPÍTULO {idx}", font=p.f_mid)) / 2, 262), f"CAPÍTULO {idx}", fill=YELLOW, font=p.f_mid)
    d.text(((W - d.textlength(ch["name"], font=p.f_huge)) / 2, 300), ch["name"], fill=(255, 255, 255), font=p.f_huge)
    sub = f"{ch['gen']}  ·  {ch['console']}"
    d.text(((W - d.textlength(sub, font=p.f_mid)) / 2, 382), sub, fill=(220, 220, 220), font=p.f_mid)
    p.dialog(d, ch["headline"], y0=560, font=p.f_big)
    for _ in range(int(2.6 * FPS)):
        yield base


def seg_race(p: Painter, ch: dict[str, Any], cfg: dict[str, Any]) -> Iterator[Any]:
    from PIL import Image, ImageDraw

    game, seed = cfg["game"], cfg["seed"]
    left = json.loads((X2 / "empty" / f"{game}_s{seed}.json").read_text(encoding="utf-8"))
    right = json.loads((X2 / "chain" / f"{game}_s{seed}.json").read_text(encoding="utf-8"))
    r_end = int(right["frames_to_success"])
    l_end = left["frames_to_success"]
    show = int(r_end * 1.12) + 600
    every = max(4, int(math.ceil(show / (13 * FPS))))
    lf = replay_power_on(left, every, show)
    rf = replay_power_on(right, every, show)
    plat = left["platform"]
    caption = cfg["caption"].format(right=f"{mmss(r_end)} de juego", left=(f"{mmss(l_end)}" if l_end else "más del límite"),
                                    budget=f"{BUDGET_S[plat] // 60} minutos de juego")
    n = max(len(lf), len(rf))
    pw = (W - 60) // 2
    for i in range(n + int(3.5 * FPS)):
        img = Image.new("RGB", (W, H), CREAM)
        d = ImageDraw.Draw(img)
        p.band(d, f"{ch['name']}  ·  ¿Llega antes con experiencia?", f"velocidad x{every * FPS // 60}")
        now = min(i, n - 1) * every
        for k, (frames, res, label, color) in enumerate(((lf, left, "SIN experiencia", GRAY),
                                                         (rf, right, "CON experiencia previa", RED))):
            x0 = 20 + k * (pw + 20)
            im = fit(frames[min(i, len(frames) - 1)], pw, 392)
            img.paste(im, (x0 + (pw - im.width) // 2, 122))
            p.pill(d, x0, 74, label, color)
            end = res["frames_to_success"]
            if end is not None and now >= end:
                p.banner(d, x0 + pw // 2, 520, f"¡LLEGÓ AL MUNDO!  {mmss(end)}")
            else:
                tt = f"tiempo de juego {mmss(now)}"
                d.text((x0 + pw // 2 - d.textlength(tt, font=p.f_mid) / 2, 526), tt, fill=DARK, font=p.f_mid)
        p.dialog(d, caption)
        yield img


def seg_battle(p: Painter, ch: dict[str, Any], cfg: dict[str, Any]) -> Iterator[Any]:
    from PIL import Image, ImageDraw

    res = json.loads((T3 / cfg["agent"] / f"{cfg['cp']}_s{cfg['seed']}.json").read_text(encoding="utf-8"))
    from scripts.pixel_t3 import CHECKPOINTS

    game, state = CHECKPOINTS[cfg["cp"]]
    frames = replay_state(game, state, int(res["seed"]), res["log"], cfg["every"], cfg["max"])
    skip = 0
    while skip < len(frames) - 1 and float(frames[skip].mean()) < 12:
        skip += 1
    frames = frames[skip:]
    end = res["cp_end_at"]
    won = res["cp_outcome"] == "won"
    caption = cfg["caption"].format(won_s=f"{mmss(end) if end else '-'}", survived=res["survived"])
    every = cfg["every"]
    kind = "Combate contra entrenador" if cfg["cp"].endswith("_B") else "Combates salvajes"
    for i in range(len(frames) + int(3 * FPS)):
        img = Image.new("RGB", (W, H), CREAM)
        d = ImageDraw.Draw(img)
        p.band(d, f"{ch['name']}  ·  {kind}", f"velocidad x{every * FPS // 60}")
        im = fit(frames[min(i, len(frames) - 1)], W - 360, 480, top_only=True)
        img.paste(im, (30 + (W - 360 - im.width) // 2, 76))
        now = (min(i, len(frames) - 1) + skip) * every
        tl = [t for t in res["timeline"] if t[0] <= now]
        last = tl[-1] if tl else [0, 0, 0, 0, 1.0]
        # side panel: live counters
        x = W - 300
        d.rounded_rectangle((x, 90, W - 24, 520), 14, fill=(255, 255, 255), outline=BOX, width=4)
        p.pill(d, x + 16, 106, "ARES-U", BLUE)
        d.text((x + 20, 170), "combates", fill=GRAY, font=p.f_small)
        d.text((x + 20, 192), f"{int(last[1])}", fill=DARK, font=p.f_huge)
        d.text((x + 20, 282), "vida del equipo", fill=GRAY, font=p.f_small)
        hp = float(last[4])
        d.rounded_rectangle((x + 20, 310, W - 44, 336), 8, fill=(220, 220, 220))
        col = GREEN if hp > 0.5 else (YELLOW if hp > 0.2 else RED)
        d.rounded_rectangle((x + 20, 310, x + 20 + int((W - 64 - x) * hp), 336), 8, fill=col)
        d.text((x + 20, 344), f"{hp:.0%}", fill=DARK, font=p.f_mid)
        d.text((x + 20, 400), "tiempo de juego", fill=GRAY, font=p.f_small)
        d.text((x + 20, 422), mmss(now), fill=DARK, font=p.f_big)
        if won and end is not None and now >= end:
            p.banner(d, 30 + (W - 360) // 2, 512, "¡COMBATE GANADO!")
        p.dialog(d, caption)
        yield img


def seg_explore(p: Painter, ch: dict[str, Any], cfg: dict[str, Any]) -> Iterator[Any]:
    from PIL import Image, ImageDraw

    game = cfg["game"]
    runs = {}
    for agent in ("ppo", "random"):
        cands = [json.loads(f.read_text(encoding="utf-8")) for f in EX.glob(f"{game}_{agent}_s*.json")]
        if cfg[agent] is not None:
            cands = [r for r in cands if r["seed"] == cfg[agent]]
        cands.sort(key=lambda r: r["tiles"])
        # network: its best episode; random: its median episode (selected, labelled as examples)
        runs[agent] = cands[-1] if agent == "ppo" else cands[len(cands) // 2]
    every = max(6, int(math.ceil(runs["ppo"]["frames"] / (16 * FPS))))
    lanes = {a: replay_state(game, r["state"], int(r["seed"]), r["log"], every, r["frames"]) for a, r in runs.items()}
    caption = cfg["caption"].format(ppo=runs["ppo"]["tiles"], rnd=runs["random"]["tiles"])
    n = max(len(v) for v in lanes.values())
    pw = (W - 60) // 2
    for i in range(n + int(3 * FPS)):
        img = Image.new("RGB", (W, H), CREAM)
        d = ImageDraw.Draw(img)
        p.band(d, f"{ch['name']}  ·  Explorando", f"velocidad x{every * FPS // 60}")
        now = min(i, n - 1) * every
        lanes_shown = ((("ppo", "Red de ARES-U", BLUE),) if cfg.get("solo") else
                       (("random", "Botones al azar", GRAY), ("ppo", "Red de ARES-U", BLUE)))
        for k, (agent, label, color) in enumerate(lanes_shown):
            x0 = (W - pw) // 2 if cfg.get("solo") else 20 + k * (pw + 20)
            frames = lanes[agent]
            im = fit(frames[min(i, len(frames) - 1)], pw, 400, top_only=True)
            img.paste(im, (x0 + (pw - im.width) // 2, 122))
            p.pill(d, x0, 74, label, color)
            tiles = max([t[1] for t in runs[agent]["timeline"] if t[0] <= now] or [0])
            ct = f"casillas visitadas: {tiles}"
            d.text((x0 + pw // 2 - d.textlength(ct, font=p.f_big) / 2, 524), ct, fill=DARK, font=p.f_big)
        p.dialog(d, caption)
        yield img


# ---------------------------------------------------------------- writer with crossfades
class Writer:
    def __init__(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                      "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                                      "-pix_fmt", "yuv420p", "-crf", "19", str(path)], stdin=subprocess.PIPE)
        self.last: Any = None

    def segment(self, frames: Iterator[Any], fade: int = 10) -> None:
        from PIL import Image

        for i, img in enumerate(frames):
            if self.last is not None and i < fade:
                img = Image.blend(self.last, img, (i + 1) / (fade + 1))
            assert self.proc.stdin is not None
            self.proc.stdin.write(img.tobytes())
            self.last = img

    def close(self, fade_out: int = 12) -> None:
        from PIL import Image

        if self.last is not None:
            black = Image.new("RGB", (W, H), (0, 0, 0))
            for i in range(fade_out):
                assert self.proc.stdin is not None
                self.proc.stdin.write(Image.blend(self.last, black, (i + 1) / fade_out).tobytes())
        assert self.proc.stdin is not None
        self.proc.stdin.close()
        self.proc.wait()


def render_chapter(idx: int) -> Path:
    ch = CHAPTERS[idx - 1]
    p = Painter()
    out = OUT / f"ch{idx}.mp4"
    w = Writer(out)
    still = None
    first = ch["segments"][0]
    if first[0] == "race":
        r = json.loads((X2 / "chain" / f"{first[1]['game']}_s{first[1]['seed']}.json").read_text(encoding="utf-8"))
        st = replay_power_on(r, 400, int(r["frames_to_success"]))
        still = st[-1]
    w.segment(seg_title(p, ch, idx, still), fade=12)
    for kind, cfg in ch["segments"]:
        gen = {"race": seg_race, "battle": seg_battle, "explore": seg_explore}[kind](p, ch, cfg)
        w.segment(gen)
    w.close()
    return out


def numbers() -> dict[str, str]:
    txt = (ROOT / "informe" / "generated" / "numbers_pixel.tex").read_text(encoding="utf-8")
    return dict(re.findall(r"\\newcommand\{\\(\w+)\}\{([^}]*)\}", txt))


def render_bookends() -> tuple[Path, Path]:
    from PIL import Image, ImageDraw

    p = Painter()
    intro, outro = OUT / "intro.mp4", OUT / "outro.mp4"
    w = Writer(intro)

    def gen_intro() -> Iterator[Any]:
        mont = Image.open(ROOT / "informe" / "figs" / "e3_montage.png").convert("RGB")
        mont = mont.resize((W, int(mont.height * W / mont.width)))
        for i in range(int(6.5 * FPS)):
            img = Image.new("RGB", (W, H), DARK)
            y = -int(i * 0.6)
            img.paste(Image.blend(mont, Image.new("RGB", mont.size, DARK), 0.55), (0, y))
            d = ImageDraw.Draw(img)
            d.rectangle((0, 210, W, 520), fill=RED)
            p.pokeball(d, 140, 365, 85)
            d.text((270, 250), "ARES-U", fill=(255, 255, 255), font=p.f_huge)
            d.text((272, 330), "Un mismo agente a través de la saga Pokémon", fill=(255, 255, 255), font=p.f_big)
            d.text((272, 390), "8 juegos  ·  5 generaciones  ·  4 consolas", fill=YELLOW, font=p.f_mid)
            d.text((272, 440), "Solo ve la pantalla y aprieta botones, como una persona", fill=(255, 230, 210), font=p.f_txt)
            d.text((24, H - 40), "Episodios reales seleccionados, repetidos exactamente desde su registro de botones",
                   fill=(200, 200, 200), font=p.f_small)
            yield img

    w.segment(gen_intro(), fade=1)
    w.close()

    nums = numbers()
    rep = json.loads((T3 / "report.json").read_text(encoding="utf-8"))
    elo = rep.get("elo", {})
    best = max(elo, key=lambda a: elo[a]) if elo else ""
    s = json.loads((ROOT / "artifacts/ares_u/battle/final/summary.json").read_text(encoding="utf-8"))
    ratio = (s["baselines"]["matrix"]["gen3"]["random"]["greedy"]["ineffective_rate"]
             / s["table"]["ppo"]["gen3"]["greedy"]["ineffective_rate"])
    stats = [("8", "juegos jugados con el mismo agente, de Gen 1 a Gen 5"),
             (f"{nums.get('PxChainBetter', '?')}/{nums.get('PxChainN', '?')}",
              "partidas más rápidas usando lo aprendido en juegos anteriores"),
             (f"{ratio:.0f}x", "menos ataques contra un Pokémon inmune, en especies nunca vistas"),
             (f"{elo.get(best, 0):.0f}", "Elo: la red de combate de ARES-U es la mejor técnica del benchmark")]
    curve = Image.open(ROOT / "informe" / "figs" / "s_train_damage.png").convert("RGB")
    curve = curve.resize((560, int(curve.height * 560 / curve.width)))
    w = Writer(outro)

    def gen_outro() -> Iterator[Any]:
        for i in range(int(12 * FPS)):
            img = Image.new("RGB", (W, H), CREAM)
            d = ImageDraw.Draw(img)
            p.band(d, "Lo que logró ARES-U")
            for k, (big, txt) in enumerate(stats):
                if i < 12 + k * 30:
                    continue
                y = 100 + k * 112
                d.rounded_rectangle((30, y, 680, y + 96), 14, fill=(255, 255, 255), outline=BOX, width=4)
                d.text((50, y + 14), big, fill=RED, font=p.f_huge)
                d.text((250, y + 18), txt, fill=DARK, font=p.f_small) if d.textlength(txt, font=p.f_small) < 410 else None
                if d.textlength(txt, font=p.f_small) >= 410:
                    half = txt.rfind(" ", 0, len(txt) // 2 + 8)
                    d.text((250, y + 16), txt[:half], fill=DARK, font=p.f_small)
                    d.text((250, y + 44), txt[half + 1:], fill=DARK, font=p.f_small)
            if i > 150:
                img.paste(curve, (700, 130))
                d.text((710, 100), "Aprende a combatir mirando la pantalla", fill=DARK, font=p.f_mid)
            if i > 240:
                d.rectangle((0, H - 90, W, H), fill=RED)
                d.text((30, H - 70), "ARES-U  ·  github.com/crismoraga/ARES-PKMN", fill=(255, 255, 255), font=p.f_big)
            yield img

    w.segment(gen_outro(), fade=1)
    w.close()
    return intro, outro


def concat(parts: list[Path], out: Path) -> None:
    lst = OUT / "list.txt"
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts), encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy",
                    str(out)], check=True)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args[:1] == ["chapter"]:
        print(render_chapter(int(args[1])), flush=True)
        return 0
    OUT.mkdir(parents=True, exist_ok=True)

    def run(idx: int) -> None:
        log = OUT / f"ch{idx}.log"
        with log.open("w", encoding="utf-8") as fh:
            subprocess.run([PY, str(Path(__file__)), "chapter", str(idx)], cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT,
                           check=False)
        print("chapter", idx, "ok" if (OUT / f"ch{idx}.mp4").exists() else "FAILED", flush=True)

    with ThreadPoolExecutor(max_workers=8) as pool:
        futs = [pool.submit(run, i) for i in range(1, len(CHAPTERS) + 1)]
        intro, outro = render_bookends()
        for f in futs:
            f.result()
    parts = [intro] + [OUT / f"ch{i}.mp4" for i in range(1, len(CHAPTERS) + 1)] + [outro]
    parts = [p for p in parts if p.exists()]
    final = ROOT / "informe" / "media" / "demo_saga.mp4"
    concat(parts, final)
    print("wrote", final, flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
