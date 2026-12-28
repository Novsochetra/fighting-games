"""The walls painted for the back of hollows: an old laterite culvert, warm and dim, and the wet
sandstone under the causeway with day coming through its slots from the far side. The game lays them
from a back's left end with the last row on its floor, so the best of them stands low and to the left;
both keep to middle tones, for a dark raider has to stand out from them.

    ~/flux3-env/bin/python bc_kit_backs.py
"""
import numpy as np
from PIL import Image

from bc_art import save
from bc_kit_ashlar import ashlar
from bc_kit_growth import mossed, recoloured
from bc_kit_light import lit, pitted
from bc_kit_marks import streaked
from bc_kit_openings import SIZE, edges, jar, opening, threads
from bc_kit_tones import calmed, noise, paint, ramp, stacked

RUST = ramp('#26312f', '#393431', '#523c32', '#6b4533', '#834f36', '#995c3d', '#ad6d48', '#c08258', '#d09a70', '#deb18a')
TAN = ramp('#26312f', '#3a3a35', '#514a3e', '#695a47', '#806c52', '#96805f', '#aa9570', '#bcaa86', '#cdbf9f', '#dcd2b8')
WET = ramp('#17333a', '#234349', '#335358', '#466566', '#5b7773', '#728a80', '#8a9d8f', '#a4b2a0', '#c0c9b4', '#dde2cd')
BUFF = ramp('#17333a', '#2c4648', '#445a55', '#5f6e61', '#7a826d', '#94977c', '#adae8f', '#c4c4a6', '#d9d8bf', '#ecebd8')
MOSS = ramp('#24413d', '#38564a', '#527055', '#748c62', '#9aa876')
CLAY = ramp('#33332f', '#5f4233', '#8c5a3e', '#b5784f', '#d9a273')
BARK = ramp('#352f2a', '#5b4a3a', '#7f6a52', '#a38d6e')
DAY = ramp('#7fa9a2', '#a3c4b6', '#c5dac6', '#e0ead3', '#f4f4df')

DIM = dict(own=0.5, broad=0.5, rough=0.42, fall=0.4, foot=2.1, joint=1.1, reach=3, quiet=0.4)
# left, how wide, how far over the floor its sill and its head stand
NICHES = ((58, 13, 11, 27), (139, 15, 12, 30), (262, 13, 10, 25))
SLOTS = ((21, 11, 13, 41), (49, 11, 13, 41), (118, 13, 10, 46), (196, 9, 15, 37), (222, 9, 15, 37), (302, 13, 10, 44))


def gloom(foot, high):
    """Light lies on the lower half of the wall; it is lost at the very foot and up under the roof."""
    over = SIZE[1] - 1 - np.arange(SIZE[1])[:, None]
    ragged = noise(SIZE, (26, 9), 71) * 4

    return -np.clip((over + ragged - high[0]) / high[1], 0, 1) * high[2] - np.clip((foot - over + ragged * 0.4) / foot, 0, 1) * 1.1


def culvert():
    labels = ashlar(SIZE, dict(wide=(15, 38), beds=(7, 9), deep=(0.42, 0.52, 0.06), waver=1.1, worn=2), 21)
    tones = pitted(lit(labels, dict(DIM, body=4.9, round=1.4, edge=0.9, joint=2.2, foot=2.9), 22), labels, 330, 23)
    tones = calmed(streaked(tones, labels, 46, 24)) + gloom(6, (34, 40, 1.7))
    art = recoloured(paint(tones, RUST), labels, tones, TAN, 0.1, 25)
    moss = mossed(labels, dict(patch=(20, 6), line=1.5, tone=1.6), 26, only=np.clip((np.arange(SIZE[1])[:, None] - 190) / 14, 0, 1) * 0.7)
    held = np.full(SIZE[::-1], np.nan)
    frame = held.copy()
    for number, place in enumerate(NICHES):
        inside = opening(place)
        frame = edges(inside, frame)
        frame[inside] = 1.6
        frame[inside & (np.arange(SIZE[1])[:, None] > SIZE[1] - 1 - place[2] - 4)] = 2.4
        jar(held, place[0] + 3 + number, place[2])
    hung = threads(((9, 60, 42), (12, 60, 26), (66, 52, 30), (108, 60, 38), (176, 56, 44), (180, 56, 24), (243, 60, 34), (330, 60, 46), (335, 60, 28)), 27)

    return stacked(art, paint(frame, RUST), paint(moss, MOSS), paint(held, CLAY), paint(hung, BARK))


def daylight(inside):
    """How much of the day from the slots falls on the wall round them, most of it under a sill."""
    rows, columns = np.indices(SIZE[::-1])
    out = np.zeros(SIZE[::-1])
    for left, wide, sill, head in SLOTS:
        across = np.maximum(0, np.abs(columns - left - wide / 2) - wide / 2)
        over = SIZE[1] - 1 - rows
        away = np.hypot(across * 1.3, np.maximum(0, np.maximum(over - head, (sill - over) * 0.7)))
        out = np.maximum(out, np.clip(1 - away / 17, 0, 1))
    out[inside] = 0

    return out


def spillway():
    labels = ashlar(SIZE, dict(wide=(15, 40), beds=(8, 11), deep=(0.5, 0.42, 0.08), waver=1, worn=2), 41)
    inside = np.any([opening(place) for place in SLOTS], 0)
    tones = lit(labels, dict(DIM, body=3.9, round=1.4, edge=1.1), 42)
    tones = calmed(streaked(tones, labels, 90, 44)) + gloom(5, (44, 40, 1.7))
    glow = daylight(inside)
    tones = tones + np.where(labels > 0, np.round(glow * 3) * 0.75, 0)
    art = recoloured(paint(tones, WET), labels, tones, BUFF, 0.24, 45)
    moss = mossed(labels, dict(patch=(18, 6), line=1.25, tone=1.8), 46, only=np.clip((np.arange(SIZE[1])[:, None] - 180) / 24, 0, 1) * 0.6)
    moss[inside] = np.nan
    over = SIZE[1] - 1 - np.arange(SIZE[1])[:, None]
    sky = np.where(inside, np.clip((over - 8) / 9 + noise(SIZE, (6, 2), 47) * 0.5, 0, 4), np.nan)
    wet = wet_sills(inside)

    return stacked(art, paint(moss, MOSS), paint(edges(inside, np.full(SIZE[::-1], np.nan)), BUFF), paint(sky, DAY), paint(wet, DAY))


def wet_sills(inside):
    """Water runs from the sills in bright threads that break up as they go down."""
    random = np.random.default_rng(48)
    out = np.full(SIZE[::-1], np.nan)
    for left, wide, sill, _ in SLOTS:
        for x in random.choice(np.arange(left, left + wide), 3, replace=False):
            for step in range(int(random.integers(3, sill))):
                if random.random() > step / sill * 0.8:
                    out[SIZE[1] - sill + step, x] = 1.4 - step / sill
    out[inside] = np.nan

    return out


if __name__ == '__main__':
    for name, wall in (('baray', culvert), ('cause', spillway)):
        save(Image.fromarray(wall()), f'bc-{name}-back.png')
        print(name, 'back done')
