import numpy as np
from desk import Scene
from instruments import AH, boom, choir, deep, drawn_in, felt_piano, glass, OO, random, RATE, strings, wind

# seconds from the start of a scene to the next, as the story's own pace makes them
LASTS = {'nothing': 7.5, 'bang': 13.75, 'dark': 13.75, 'stars': 11.25, 'galaxies': 11.1, 'home': 8.5, 'giant': 9.2, 'dust': 15, 'worlds': 13}


def nothing():
    scene = Scene(LASTS['nothing'], 1.5)

    scene.add(wind(9, 180, 900, 3, 2.5), 0, 0.5, 0.6)
    scene.add(deep('d2', 9, 3.5, 1.2, 0.45), 0, 0.10)
    scene.add(drawn_in(3.4, [('d5', -0.5), ('a5', 0.5), ('e6', 0)]), 4.1, 0.9, 0.7)

    return scene


def bang():
    scene = Scene(LASTS['bang'])

    scene.add(boom(10), 0, 1.25, 0.55)
    scene.add(boom(7, 60, 24, 1500), 0.9, 0.5, 0.7)
    scene.add(strings(['d2', 'a2', 'd3', 'a3', 'd4', 'fs4'], 13, 0.25, 8, 2600), 0.05, 0.34, 0.6)
    scene.add(choir(['d4', 'a4', 'd5', 'fs5'], 9, 0.5, 7), 0.1, 0.2, 0.9)
    scene.add(deep('d2', 15, 0.3, 7, 0.55), 0, 0.2)
    scene.add(strings(['g3', 'b3', 'd4'], 9, 3.5, 4, 1300), 7.5, 0.16, 0.8)

    for i, name in enumerate(['a5', 'd6', 'fs6', 'e6', 'a6', 'd7', 'b5', 'fs6']):
        scene.add(glass(name, 5, random.uniform(-0.9, 0.9)), 1.4 + i * 1.15 + random.uniform(-0.2, 0.2), 0.055, 0.9)

    return scene


def dark():
    scene = Scene(LASTS['dark'])

    scene.add(deep('d2', 18, 3, 6, 0.42), 0, 0.2, 0.5)
    scene.add(strings(['d3', 'a3', 'bb3'], 17, 4.5, 6, 700), 0, 0.2, 0.7)
    scene.add(choir(['d3', 'a3'], 13, 5, 6, OO), 1.5, 0.15, 1)
    scene.add(wind(16, 160, 1300, 4, 6, 0.25), 0, 0.75, 0.6)

    for at, name, place in [(3.2, 'bb5', -0.6), (6.9, 'e6', 0.7), (10.4, 'a5', -0.2)]:
        scene.add(glass(name, 6, place), at, 0.05, 1)

    return scene


def stars():
    scene = Scene(LASTS['stars'])

    scene.add(deep('bb1', 9, 2, 4, 0.55), 0, 0.17)
    scene.add(deep('f2', 9, 3, 5, 0.5), 5.8, 0.15)
    scene.add(strings(['bb2', 'f3', 'd4'], 9, 2.5, 4, 1100), 0, 0.2, 0.6)
    scene.add(strings(['f3', 'c4', 'a4', 'c5'], 12, 4.5, 6, 2200), 5.4, 0.25, 0.7)
    scene.add(choir(['c5', 'f5'], 9, 4, 5, AH), 7, 0.11, 1)

    lights = ['f5', 'a5', 'c6', 'd6', 'f6', 'g6', 'a6', 'c7']
    at = 1.6
    for i in range(30):
        scene.add(glass(random.choice(lights), 4.5, random.uniform(-0.95, 0.95)), at, 0.02 + 0.045 * i / 30, 0.85)
        at += max(0.13, 0.75 - i * 0.026) * random.uniform(0.7, 1.3)

    return scene


def galaxies():
    scene = Scene(LASTS['galaxies'])

    chords = [(0, 'd2', ['d3', 'a3', 'f4', 'a4'], ['d5', 'f5']), (3.7, 'bb1', ['d3', 'bb3', 'f4', 'bb4'], ['d5', 'f5']), (7.4, 'c2', ['e3', 'c4', 'g4', 'c5'], ['e5', 'g5'])]
    for at, root, middle, top in chords:
        scene.add(deep(root, 5.6, 0.9, 2, 0.58), at, 0.2)
        scene.add(strings(middle, 6, 1.1, 2.4, 2700), at, 0.3, 0.55)
        scene.add(choir(top, 6, 1.3, 2.4), at, 0.19, 0.9)
        scene.add(boom(5, 70, 36, 700), at, 0.2, 0.6)

    scene.add(wind(12, 300, 2600, 3, 5, 0.8), 0, 0.5, 0.5)

    return scene


MOTIF = [(0.4, 'a4'), (1.3, 'd5'), (2.2, 'e5'), (3.1, 'f5'), (4.9, 'e5'), (5.8, 'c5'), (6.7, 'd5')]


def home():
    scene = Scene(LASTS['home'])

    scene.add(deep('f2', 11, 1.5, 5, 0.45), 0, 0.14)
    scene.add(strings(['f3', 'a3', 'c4'], 11, 2, 5, 1000), 0, 0.17, 0.7)

    for at, name in MOTIF:
        scene.add(felt_piano(name, 6, 0.5, 0.15), at, 0.19, 0.6)

    for at, name in [(0.4, 'f3'), (3.1, 'c4'), (4.9, 'c3'), (6.7, 'bb3')]:
        scene.add(felt_piano(name, 6, 0.45, -0.25), at, 0.16, 0.5)

    return scene


def giant():
    scene = Scene(LASTS['giant'], 1.2)

    scene.add(deep('d2', 9.6, 2, 0.6, 0.6), 0, 0.2)
    scene.add(strings(['d3', 'eb3', 'a3'], 9.4, 6, 0.4, 1500), 0, 0.3, 0.5)
    scene.add(choir(['d4', 'eb4'], 9.2, 7, 0.3, OO), 0, 0.2, 0.8)

    beats, at, gap = [], 0.8, 1.25
    while at < 8.7:
        beats.append(at)
        at += gap
        gap *= 0.86

    for i, beat in enumerate(beats):
        scene.add(boom(2.2, 62, 34, 500), beat, 0.16 + 0.014 * i, 0.4)

    scene.add(drawn_in(4.6, [('d5', -0.6), ('eb5', 0.6), ('a5', 0), ('d6', 0.3)]), 4.6, 1.3, 0.6)

    return scene


def dust():
    scene = Scene(LASTS['dust'])

    scene.add(boom(10, 110, 26, 7500), 0, 1.35, 0.6)
    scene.add(boom(6, 55, 24, 900), 1.1, 0.5, 0.8)
    scene.add(deep('g1', 17, 0.6, 7, 0.6), 0, 0.17)
    scene.add(strings(['g2', 'd3', 'g3', 'b3', 'd4'], 10, 1.6, 4, 1500), 0.4, 0.23, 0.7)
    scene.add(strings(['d3', 'a3', 'd4', 'fs4', 'a4'], 13, 3, 6, 1900), 7.4, 0.24, 0.7)

    for i in range(24):
        scene.add(glass(random.choice(['b5', 'd6', 'g6', 'a6', 'b6', 'd7']), 4.5, random.uniform(-0.95, 0.95)), 1.2 + i * 0.42 + random.uniform(-0.15, 0.15), 0.045 * (1 - i / 34), 0.9)

    scene.add(wind(12, 400, 5000, 0.2, 9, 1.2), 0.1, 0.8, 0.6)

    return scene


HOPE = [(0.3, 'fs4'), (1.2, 'a4'), (2.1, 'd5'), (3.0, 'e5'), (4.8, 'fs5'), (6.6, 'e5'), (7.5, 'd5'), (8.4, 'a5')]


def worlds():
    scene = Scene(LASTS['worlds'], 8)

    for at, root, middle in [(0, 'd2', ['d3', 'a3', 'd4', 'fs4']), (4.8, 'g1', ['g3', 'b3', 'd4', 'g4']), (8.4, 'd2', ['d3', 'a3', 'e4', 'fs4', 'a4'])]:
        scene.add(deep(root, 7.5 if at < 8 else 12, 1.2, 4, 0.52), at, 0.16)
        scene.add(strings(middle, 7.5 if at < 8 else 12, 1.6, 4, 1800), at, 0.23, 0.65)

    scene.add(choir(['a4', 'd5', 'fs5'], 11, 4, 6), 7.6, 0.14, 1)

    for at, name in HOPE:
        scene.add(felt_piano(name, 6, 0.52, 0.15), at, 0.2, 0.6)

    for at, name in [(0.3, 'd3'), (2.1, 'a3'), (4.8, 'g3'), (6.6, 'd4'), (8.4, 'd3')]:
        scene.add(felt_piano(name, 6, 0.45, -0.25), at, 0.17, 0.5)

    for i, at in enumerate([0.9, 2.3, 3.4, 5.2, 6.1, 7.7]):
        scene.add(boom(2.6, 80, 38, 900), at, 0.12, 0.8)

    return scene


def before_stars(seconds=32, seam=4):
    scene = Scene(seconds + seam, 0)

    whole = seconds + seam
    scene.add(deep('d2', whole, 0.01, 0.01, 0.42), 0, 0.12, 0.3)
    scene.add(wind(whole, 150, 1100, 0.01, 0.01, 0.2), 0, 0.55, 0.5)

    sound = scene.dry + scene.wet
    edge = int(seam * RATE)
    ramp = np.linspace(0, np.pi / 2, edge)[:, None]
    body = sound[edge:].copy()
    body[-edge:] = body[-edge:] * np.cos(ramp) + sound[:edge] * np.sin(ramp)

    return body


SCENES = [nothing, bang, dark, stars, galaxies, home, giant, dust, worlds]
