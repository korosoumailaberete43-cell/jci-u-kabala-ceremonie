"""Bande-son originale du film (écrite à 120 BPM, 1 mesure = 2 s, 268 s).
Le tempo et les pauses de lecture sont lus dans la page du film : horizontal = 134,5 BPM, 239 s ; vertical = 126 BPM, 285 s.

Usage : python3 video/musique.py sortie.wav [video/film_vertical.html]   (demande fluidsynth, FluidR3_GM.sf2, mido, numpy, ffmpeg)
"""
import json
import os
import random
import re
import subprocess
import sys
import tempfile
import wave

import mido
import numpy as np

SR, BPM, TPB = 44100, 120, 480
with open(sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "film.html"), encoding="utf-8") as page:
    REGLAGE = re.search(r"TEMPO=([\d.]+),(?: INS=(\[\[.*?\]\]),)?", page.read())
TEMPO = float(REGLAGE[1])  # durée réelle / durée écrite
PAUSES = json.loads(REGLAGE[2] or "[]")  # [instant du film, durée ajoutée, …]
FIN = 268 + sum(p[1] for p in PAUSES)
MES = round(FIN / 2)  # mesures de 2 s
SF2 = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
random.seed(4)

# Ré majeur : D A Bm G
ACC = [(50, [62, 66, 69]), (45, [61, 64, 69]), (47, [62, 66, 71]), (43, [59, 62, 67])]
PENTA = [62, 64, 66, 69, 71, 74, 76, 78, 81, 83, 86]

INSTR = {0: 12, 1: 46, 2: 33, 3: 48, 4: 24, 5: 61, 6: 89, 7: 14, 8: 11}  # balafon, kora, basse, cordes, guitare, cuivres, nappe, cloches, vibra
notes = []  # (debut s, duree s, canal, note, velocite)


def D(t):
    """Instant du film → instant joué, pauses comprises."""
    return t + sum(p[1] for p in PAUSES if t > p[0])


def film(s):
    """L'inverse : pendant une pause, le film reste au même instant."""
    for p in PAUSES:
        if s <= p[0]:
            return s
        if s <= p[0] + p[1]:
            return p[0]
        s -= p[1]
    return s


def n(t, d, c, h, v):
    notes.append((t, d, c, h, max(1, min(127, int(v + random.uniform(-5, 5))))))


def section(m):
    """Niveau d'énergie par mesure, calé sur les scènes du film."""
    t = film(m * 2)
    if t < 4: return "souffle"
    if t < 8: return "ouverture"
    if t < 18: return "marche"
    if t < 24: return "plein"
    if t < 36: return "marche"
    if t < 40: return "pause"
    if t < 54: return "plein"
    if t < 60: return "pause"
    if t < 68: return "plein"
    if t < 72: return "sommet"
    if t < 86: return "plein"
    if t < 94: return "marche"
    if t < 100: return "voyage"
    if t < 106: return "plein"
    if t < 110: return "pause"
    if t < 120: return "plein"
    if t < 124: return "marche"
    if t < 132: return "plein"
    if t < 136: return "doux"
    if t < 158: return "plein"
    if t < 180: return "voyage"
    if t < 200: return "plein"
    if t < 204: return "marche"
    if t < 208: return "plein"
    if t < 210: return "pause"
    if t < 224: return "sommet"
    if t < 232: return "plein"
    if t < 236: return "pause"
    if t < 240: return "doux"
    if t < 248: return "emotion"
    if t < 256: return "plein"
    if t < 260: return "sommet"
    return "final"


# motifs de balafon (double-croche, index dans PENTA relatif)
MOTIFS = [
    [(0, 5), (3, 6), (6, 5), (8, 7), (10, 6), (11, 5), (14, 4)],
    [(0, 4), (3, 5), (5, 6), (6, 5), (9, 4), (11, 5), (12, 6), (14, 7)],
    [(0, 7), (2, 6), (3, 5), (6, 6), (8, 5), (11, 4), (14, 5)],
    [(0, 5), (3, 4), (6, 3), (8, 4), (10, 5), (12, 6), (14, 5), (15, 4)],
]

for m in range(MES):
    t0, s = m * 2.0, section(m)
    basse, acc = ACC[m % 4]
    dc = 0.125  # double-croche
    # nappe et cordes
    if s != "final":
        if m >= 1:
            for h in acc:
                n(t0, 2.05, 6, h, {"souffle": 46, "doux": 62, "emotion": 66}.get(s, 50))
        if s in ("ouverture", "emotion", "sommet", "voyage", "pause", "plein"):
            v = {"sommet": 78, "emotion": 76, "voyage": 58, "pause": 66, "plein": 48, "ouverture": 58}[s]
            for h in acc:
                n(t0, 2.0, 3, h + 12, v)
    # kora : arpège
    if s in ("souffle", "doux", "emotion", "voyage", "marche", "pause", "plein", "sommet", "ouverture"):
        gamme = [acc[0], acc[1], acc[2], acc[0] + 12, acc[1] + 12, acc[2] + 12]
        ordre = [0, 2, 3, 4, 5, 4, 3, 2] if m % 2 else [5, 3, 4, 2, 3, 1, 2, 0]
        if s != "souffle" or m == 1:
            v = {"doux": 82, "emotion": 88, "voyage": 80, "souffle": 58}.get(s, 62)
            for k, i in enumerate(ordre):
                n(t0 + k * 0.25, 0.6, 1, gamme[i], v - (k % 2) * 10)
    # balafon
    if s in ("marche", "plein", "sommet", "voyage"):
        for pos, i in MOTIFS[m % 4]:
            h = PENTA[i]
            n(t0 + pos * dc, 0.22, 0, h, 92 if pos % 4 == 0 else 78)
            if s in ("sommet",) or (s == "plein" and m % 8 >= 4):
                n(t0 + pos * dc, 0.22, 8, h + 12, 52)
    # guitare (contretemps)
    if s in ("plein", "sommet", "voyage"):
        for pos in (2, 6, 7, 10, 14):
            for h in acc:
                n(t0 + pos * dc, 0.13, 4, h, 58)
    # basse
    if s in ("marche", "plein", "sommet", "voyage"):
        for pos, dec in ((0, 0), (3, 0), (6, 7), (8, 0), (11, 0), (14, 12 if m % 2 else 7)):
            n(t0 + pos * dc, 0.24, 2, basse - 12 + dec, 98)
    elif s in ("ouverture", "pause", "emotion"):
        n(t0, 1.9, 2, basse - 12, 84)
    # cuivres
    if s == "sommet":
        for pos, d in ((0, .4), (6, .2), (8, .5)):
            for h in acc:
                n(t0 + pos * dc, d, 5, h, 80)
    # percussions
    if s in ("marche", "plein", "sommet", "voyage"):
        for b in range(4):
            if s != "voyage" or b % 2 == 0:
                n(t0 + b * .5, .1, 9, 36, 106 if s != "marche" else 88)
        for k in range(16):
            n(t0 + k * dc, .05, 9, 82, 62 if k % 4 == 2 else 40)
        for pos, h, v in ((0, 64, 80), (3, 63, 84), (4, 62, 66), (6, 63, 88), (7, 64, 70), (10, 63, 90), (12, 62, 70), (14, 63, 84), (15, 64, 76)):
            n(t0 + pos * dc, .1, 9, h, v)
        if s in ("plein", "sommet"):
            for b in (1, 3):
                n(t0 + b * .5, .1, 9, 39, 82)
        if s == "sommet":
            for b in range(4):
                n(t0 + b * .5 + .25, .1, 9, 46, 60)
    # roulement avant un changement d'énergie
    if m + 1 < MES and section(m + 1) != s and section(m + 1) in ("plein", "sommet", "marche", "ouverture", "voyage"):
        for k in range(8):
            n(t0 + 1 + k * dc, .1, 9, [64, 64, 63, 63, 62, 62, 63, 63][k], 58 + k * 7)
    if m and section(m) != section(m - 1) and s in ("ouverture", "marche", "plein", "sommet"):
        n(t0, 1.5, 9, 49, 84)

# battements de l'introduction, puis accord final
for t in (0, .22, 1, 1.22, 2, 2.22, 3, 3.22):
    n(t, .2, 9, 41, 84 if t % 1 == 0 else 60)
for h in (38, 50, 57, 62, 66, 69, 74):
    n(D(260), 6.5, 3, h, 84)
    n(D(260), 6.5, 6, h, 70)
for k, h in enumerate((62, 66, 69, 74, 78, 81, 86, 90)):
    n(D(260) + k * .125, 3, 1, h, 88)
    n(D(262) + k * .25, 3, 7, h, 48)
n(D(260), 3, 9, 49, 100)
n(D(260), .5, 9, 36, 118)
# cloches sur les distinctions
for t in (211.5, 215.5, 219.5):
    for k, h in enumerate((74, 78, 81, 86)):
        n(D(t) + k * .125, 2, 7, h, 66)
# le socle : 18 blocs tombent en roulement de tambours, puis un carillon à chaque page de formations en ligne
for k in range(18):
    n(D(67.75) + k * .045, .1, 9, (41, 43, 45, 47, 48, 50)[k // 3], 56 + k * 3)
for t in (93.3, 96.5, 99.5, 102.5):
    n(D(t), .5, 8, 81, 84)
    n(D(t) + .125, .9, 8, 86, 88)


def rendre(tmp):
    mid = mido.MidiFile(ticks_per_beat=TPB)
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    ev = [(0, 0, mido.MetaMessage("set_tempo", tempo=round(mido.bpm2tempo(BPM) * TEMPO)))]
    vol = {0: 104, 1: 100, 2: 92, 3: 74, 4: 58, 5: 62, 6: 66, 7: 70, 8: 54, 9: 92}
    pan = {0: 48, 1: 82, 2: 64, 3: 64, 4: 34, 5: 74, 6: 64, 7: 90, 8: 40, 9: 64}
    for c in range(10):
        if c in INSTR:
            ev.append((0, 0, mido.Message("program_change", channel=c, program=INSTR[c])))
        ev.append((0, 0, mido.Message("control_change", channel=c, control=7, value=vol[c])))
        ev.append((0, 0, mido.Message("control_change", channel=c, control=10, value=pan[c])))
        ev.append((0, 0, mido.Message("control_change", channel=c, control=91, value=30 if c in (2, 9) else 58)))
    tic = lambda t: int(round(t * BPM / 60 * TPB))
    for t, d, c, h, v in notes:
        ev.append((tic(t), 2, mido.Message("note_on", channel=c, note=h, velocity=v)))
        ev.append((tic(t + d), 1, mido.Message("note_off", channel=c, note=h, velocity=0)))
    ev.sort(key=lambda e: (e[0], e[1]))
    prec = 0
    for t, _, msg in ev:
        tr.append(msg.copy(time=t - prec))
        prec = t
    mid.save(f"{tmp}/m.mid")
    subprocess.run(["fluidsynth", "-ni", "-g", "0.6", "-r", str(SR), "-F", f"{tmp}/m.wav", SF2, f"{tmp}/m.mid"],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    with wave.open(f"{tmp}/m.wav") as w:
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, 2).astype(np.float64) / 32768
    out = np.zeros((round(FIN * TEMPO * SR), 2))
    k = min(len(a), len(out))
    out[:k] = a[:k]
    return out


def souffle(d, monte=True):
    """Bruit filtré qui monte (transition)."""
    k = int(d * SR)
    rng = np.random.default_rng(3)
    x, y1, y2, out = rng.standard_normal((k, 2)), np.zeros(2), np.zeros(2), np.zeros((k, 2))
    p = np.linspace(0, 1, k)
    f = 250 + 5500 * (p ** 2 if monte else (1 - p) ** 2)
    al = 1 - np.exp(-2 * np.pi * f / SR)
    for i in range(k):
        y1 += al[i] * (x[i] - y1)
        y2 += 0.02 * (y1 - y2)
        out[i] = y1 - y2
    env = (p ** 2.2 if monte else (1 - p) ** 2.5) * np.minimum(1, (1 - p) * 25)
    return out * env[:, None]


def impact():
    k = int(1.6 * SR)
    t = np.arange(k) / SR
    phase = 2 * np.pi * np.cumsum(38 + 70 * np.exp(-t * 16)) / SR
    return np.repeat((np.sin(phase) * np.exp(-t * 3.4))[:, None], 2, axis=1)


def coeur():
    """Un battement de cœur, grave et doux."""
    k = int(0.4 * SR)
    t = np.arange(k) / SR
    phase = 2 * np.pi * np.cumsum(46 + 34 * np.exp(-t * 26)) / SR
    x = (np.sin(phase) + 0.3 * np.sin(2 * phase)) * np.exp(-t * 11) * np.minimum(1, t * 250)
    return np.repeat(x[:, None], 2, axis=1)


def clic():
    k = int(0.05 * SR)
    t = np.arange(k) / SR
    x = np.sin(2 * np.pi * 2300 * t) * np.exp(-t * 260) + 0.6 * np.sin(2 * np.pi * 950 * t) * np.exp(-t * 160)
    return np.repeat(x[:, None], 2, axis=1)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        a = rendre(tmp)
        a /= np.abs(a).max()

        def ajoute(x, t, g):
            i = int(t * SR)
            if i < 0:
                x, i = x[-i:], 0
            k = min(len(x), len(a) - i)
            a[i:i + k] += x[:k] * g

        sw, im, cl = souffle(0.9), impact(), clic()
        for t in (8, 15.5, 18, 24, 30, 36, 40, 54, 68, 71, 87, 93, 106, 110, 120, 124, 132, 137, 143, 148, 158, 166, 176, 181, 190, 194, 200, 208, 211.5, 215.5, 219.3, 224, 232, 235.8, 240, 248, 256, 260):
            ajoute(sw, D(t) * TEMPO - 0.85, 0.30)
        for t in (73.5, 76.5, 79, 81.5, 84):  # la caméra vole d'une formation à l'autre
            ajoute(sw, D(t + 0.05) * TEMPO - 0.85, 0.24)
            ajoute(im, D(t + 0.38) * TEMPO, 0.2)
        for t in (96.5, 99.5, 102.5, 150.6, 152.35, 154.1, 155.85, 202.6, 203.4, 204.2):  # sessions en ligne, carrousel national, pages du bulletin
            ajoute(sw, D(t) * TEMPO - 0.85, 0.15)
        for t in (4, 8, 18, 36, 40, 54, 68.52, 71, 93, 106, 120, 143, 148, 158, 176, 190, 200, 208, 211.5, 215.5, 219.3, 224, 240, 248, 256, 260):
            ajoute(im, D(t) * TEMPO, 0.42)
        for t in (88.15, 88.55, 89.25, 89.72, 90.85, 91.28):  # clics de souris de la scène Canva
            ajoute(cl, D(t) * TEMPO, 0.34)
        for k in range(6):  # le cœur de photos bat à l'image
            ajoute(coeur(), D(242 + k) * TEMPO, 0.4)
            ajoute(coeur(), D(242.28 + k) * TEMPO, 0.25)
        for k in range(13):  # frappe au clavier
            ajoute(cl, D(89.82 + k * 0.062) * TEMPO, 0.09)
        a = np.tanh(a * 1.25) / np.tanh(1.25)
        q = int(2.5 * SR)
        a[-q:] *= np.linspace(1, 0, q)[:, None] ** 1.5
        a = a / np.abs(a).max() * 0.95
        with wave.open(f"{tmp}/mix.wav", "wb") as w:
            w.setnchannels(2), w.setsampwidth(2), w.setframerate(SR)
            w.writeframes((a * 32767).astype(np.int16).tobytes())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{tmp}/mix.wav",
                        "-af", "loudnorm=I=-14:TP=-1.2:LRA=11", "-ar", "48000", os.path.abspath(sys.argv[1])], check=True)


if __name__ == "__main__":
    main()
