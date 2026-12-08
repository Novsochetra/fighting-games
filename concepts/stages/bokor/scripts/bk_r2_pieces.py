"""Round 2's small drawn pieces for Bokor, written to art/r2/:

- shelf-under-48a, shelf-under-48b, shelf-under-32: a shelf's broken stone underside, with roots,
  a hanging fern, drops about to fall and, on the last two, moss,
- ride-fog-band: the cable ride's fog band in long wisps (bk_r2_fog.py draws the one kept over it,
  so run that one after this),
- station-head-rock: a rock underside for the head station's ledge, cut from the tall cliff
  (art/shaft-cliff-tall.png, from bk_shaft_cliff.py),
- fall-hole-rim: the ragged rim over the fall's hole, broken paving, joist ends and laths,
- shaft-day-160, shaft-day-124, shaft-day-96: daylight falling into the cellar, a soft cone
  brightest on the floor with its pool,
- steam-wisp-0..3: a rising, thinning wisp of steam,
- roof-well: the roof's brick well, warm from the attic below,
- roof-chimney-plinth: the base a chimney stands on, which the fighters stand on,
- lift-opening-shaft, lift-opening-curb: the goods lift's opening in the roof.

It also writes v-r2-small.png, v-r2-light.png and v-r2-big.png, copies to view, to the folder it
is run from.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bk_r2_pieces.py
"""
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image

from bk_r2_brickwork import colour, fall_hole_rim, lift_curb, lift_shaft, plinth, well

ART = Path(__file__).resolve().parents[1] / 'art/r2'
CLIFF = Path(__file__).resolve().parents[1] / 'art/shaft-cliff-tall.png'
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32
SHADOW = (22, 39, 46)
DAYLIGHT = (214, 236, 230)
FOG_WIDTH, FOG_HEIGHT = 768, 120
STONE = [colour('#3b4b52'), colour('#4f6268'), colour('#5a6e74')]
STONE_DARK = colour('#20373f')
LEAF = [colour('#23463c'), colour('#356052'), colour('#5a7c5c')]
ROOT = [colour('#4a3a30'), colour('#6b5442')]


def clear(width, height):
    return Image.new('RGBA', (width, height), (0, 0, 0, 0))


def underside_depths(width, rng):
    # stone teeth of uneven width and depth, shallow at both ends
    depth = [0] * width
    x = 0
    while x < width:
        tooth = rng.randint(4, 9)
        deep = rng.randint(3, 8)
        if x < 3 or x > width - 6:
            deep = rng.randint(2, 3)

        for k in range(tooth):
            if x + k < width:
                depth[x + k] = deep - (1 if k in (0, tooth - 1) else 0)

        x += tooth

    return depth


def draw_stone(pixels, depth):
    for x in range(len(depth)):
        for y in range(depth[x]):
            shade = STONE[1] if y == 0 else (STONE[0] if y < depth[x] - 1 else STONE_DARK)
            if (x * 7 + y * 3) % 11 == 0:
                shade = STONE[2]

            pixels[x, y] = shade + (255,)

        if x > 0 and depth[x] != depth[x - 1]:
            for y in range(min(depth[x], depth[x - 1])):
                pixels[x, y] = STONE_DARK + (255,)


def draw_roots(pixels, depth, rng):
    width = len(depth)
    for _ in range(2):
        x = rng.randint(6, width - 8)
        length = rng.randint(7, 12)
        for y in range(length):
            x += rng.choice([0, 0, 1, -1])
            x = max(1, min(width - 2, x))
            pixels[x, depth[x] + y - 1 if y == 0 else min(17, depth[x] + y)] = ROOT[y % 2] + (255,)


def draw_fern(pixels, depth, rng):
    width = len(depth)
    stem = rng.randint(10, width - 12)
    for k in range(-4, 5):
        for y in range(6 - abs(k)):
            # the fronds bend outward below their third pixel
            x = stem + k + (1 if k > 0 and y > 2 else (-1 if k < 0 and y > 2 else 0))
            if 0 <= x < width and depth[stem] + y < 18:
                pixels[x, depth[stem] + y] = LEAF[(y + abs(k)) % 3] + (255,)


def shelf_underside(width, seed, moss):
    rng = random.Random(seed)
    image = clear(width, 18)
    pixels = image.load()
    depth = underside_depths(width, rng)
    draw_stone(pixels, depth)
    draw_roots(pixels, depth, rng)
    draw_fern(pixels, depth, rng)

    if moss:
        for x in range(width):
            if (x * 5 + seed) % 7 < 2 and depth[x] > 3:
                pixels[x, depth[x] - 1] = LEAF[1] + (255,)

    for _ in range(2):
        x = rng.randint(3, width - 4)
        y = min(16, depth[x] + 1)
        pixels[x, y] = (188, 210, 210, 255)
        pixels[x, y + 1] = (151, 178, 180, 200)

    return image


def fog_wave(seed, amplitude, across):
    # whole waves across the width, so the band wraps
    rng = random.Random(seed)
    total = np.zeros((1, FOG_WIDTH))
    for count in (1, 2, 3, 5, 8):
        swing = rng.uniform(0.4, 1)
        offset = rng.uniform(0, 6.28)
        total = total + swing * np.sin(2 * np.pi * count * across / FOG_WIDTH + offset) / count ** 0.7

    return total * amplitude


def fog_band():
    down = np.arange(FOG_HEIGHT)[:, None].astype(float)
    across = np.arange(FOG_WIDTH)[None, :].astype(float)
    top = 22 + fog_wave(1, 7, across)
    foot = 98 + fog_wave(2, 7, across)
    shoulders = np.minimum(np.clip((down - top) / 26, 0, 1), np.clip((foot - down) / 26, 0, 1))
    cover = 0.5 - 0.5 * np.cos(np.pi * shoulders)

    # a few thin wisps lying off its edges, wrapping round
    rng = random.Random(8)
    for _ in range(14):
        centre_x = rng.uniform(0, FOG_WIDTH)
        centre_y = rng.choice([rng.uniform(6, 20), rng.uniform(100, 114)])
        reach_x = rng.uniform(60, 150)
        reach_y = rng.uniform(2, 3.5)
        for shift in (-FOG_WIDTH, 0, FOG_WIDTH):
            distance = ((across - (centre_x + shift)) / reach_x) ** 2 + ((down - centre_y) / reach_y) ** 2
            cover = np.maximum(cover, np.clip(1 - distance, 0, 1) * 0.5)

    stepped = np.round(np.clip(cover, 0, 1) * 0.9 * 24) / 24
    shade = np.clip((down - 20) / 90, 0, 1)
    tint = (np.array([238, 243, 242])[None, None, :] * (1 - shade[..., None])
            + np.array([205, 218, 220])[None, None, :] * shade[..., None])
    values = np.dstack([np.broadcast_to(tint, (FOG_HEIGHT, FOG_WIDTH, 3)).astype('uint8'),
                        np.broadcast_to(stepped * 255, (FOG_HEIGHT, FOG_WIDTH)).astype('uint8')])

    return Image.fromarray(values, 'RGBA')


def ledge_profile(width, height):
    # shallow at the left, deep where it joins the cliff on the right, with a notch every 23 columns
    rng = random.Random(2)
    profile = []
    depth = 14
    for x in range(width):
        target = 14 + 44 * ((x / (width - 1)) ** 1.6)
        if x % 4 == 0:
            depth = depth + (target - depth) * 0.5 + rng.uniform(-2.5, 2.5)

        if x % 23 == 11:
            depth -= 5

        profile.append(int(max(6, min(height, depth))))

    return profile


def station_head_rock(cliff):
    # plain rock, clear of the pipe
    rock = cliff[332:392, 30:150].copy()
    height, width = rock.shape[:2]
    for x, depth in enumerate(ledge_profile(width, height)):
        rock[depth:, x, 3] = 0
        for k in range(3):
            y = depth - 1 - k
            if y >= 0 and BAYER[y % 4, x % 4] > (k + 0.5) / 3:
                rock[y, x, 3] = 0

        if depth > 3:
            rock[depth - 4:depth - 3, x, :3] = SHADOW

    rock[..., :3] = (rock[..., :3] * 0.85 + np.array(SHADOW) * 0.15).astype('uint8')
    rock[rock[..., 3] < 255, 3] = 0

    return Image.fromarray(rock, 'RGBA')


def daylight(height, top=30, foot=70):
    width = foot + 12
    cover = np.zeros((height + 8, width))
    for y in range(height):
        down = y / (height - 1)
        half = (top + (foot - top) * down) / 2
        for x in range(width):
            across = abs(x - (width - 1) / 2) / half
            if across <= 1:
                cover[y, x] = (0.10 + 0.16 * down ** 1.6) * (1 - across ** 3)

    # the pool where it lands
    for y in range(height - 5, height + 8):
        for x in range(width):
            distance = math.hypot((x - (width - 1) / 2) / (foot / 2 + 4), (y - (height + 1)) / 7)
            if distance < 1:
                cover[y, x] = max(cover[y, x], 0.42 * (1 - distance) ** 0.8)

    values = np.zeros((height + 8, width, 4), 'uint8')
    values[..., :3] = DAYLIGHT
    values[..., 3] = (cover * 255).astype('uint8')

    return Image.fromarray(values, 'RGBA')


def steam_wisp(frame):
    width, height = 18, 44
    image = clear(width, height)
    pixels = image.load()
    for y in range(height):
        rise = 1 - y / (height - 1)
        centre = 8.5 + 3.2 * math.sin(rise * 5.0 + frame * 1.57) * rise + 1.5 * rise
        half = 3.2 * (1 - rise) ** 0.6 + 0.6
        alpha = int(255 * (0.62 * (1 - rise) ** 1.1))
        # it breaks up at the top
        if rise > 0.82 and (y + frame) % 2:
            continue

        for x in range(width):
            if abs(x - centre) <= half:
                edge = abs(x - centre) / half
                if edge < 0.75:
                    pixels[x, y] = (232, 240, 238, int(alpha * (1 - edge * edge * 0.6)))
                else:
                    pixels[x, y] = (205, 220, 220, int(alpha * 0.55))

    return image


def preview(images, name, scale=4, ground=(70, 92, 100)):
    width = sum(image.width * scale + 8 for image in images)
    height = max(image.height * scale for image in images)
    sheet = Image.new('RGBA', (width, height), ground + (255,))
    x = 0
    for image in images:
        sheet.alpha_composite(image.resize((image.width * scale, image.height * scale), Image.NEAREST), (x, 0))
        x += image.width * scale + 8

    sheet.convert('RGB').save(name)


def save(image, name):
    image.save(ART / name)

    return image


def main():
    undersides = [save(shelf_underside(48, 5, False), 'shelf-under-48a.png'),
                  save(shelf_underside(48, 11, True), 'shelf-under-48b.png'),
                  save(shelf_underside(32, 23, True), 'shelf-under-32.png')]
    band = save(fog_band(), 'ride-fog-band.png')
    rock = save(station_head_rock(np.asarray(Image.open(CLIFF).convert('RGBA'))), 'station-head-rock.png')
    rim = save(fall_hole_rim(), 'fall-hole-rim.png')
    days = [save(daylight(160), 'shaft-day-160.png'), save(daylight(124), 'shaft-day-124.png'),
            save(daylight(96, top=24, foot=56), 'shaft-day-96.png')]
    wisps = [save(steam_wisp(i), f'steam-wisp-{i}.png') for i in range(4)]
    roof_well = save(well(), 'roof-well.png')
    chimney_plinth = save(plinth(), 'roof-chimney-plinth.png')
    shaft = save(lift_shaft(), 'lift-opening-shaft.png')
    curb = save(lift_curb(), 'lift-opening-curb.png')

    preview(undersides + [rim, roof_well, chimney_plinth, curb], 'v-r2-small.png', 5)
    preview(days + wisps, 'v-r2-light.png', 3, (40, 52, 60))
    ground = Image.new('RGBA', (768, 260), (96, 120, 132, 255))
    ground.alpha_composite(band, (0, 0))
    ground.alpha_composite(rock, (8, 128))
    ground.alpha_composite(shaft, (160, 128))
    ground.convert('RGB').resize((1536, 520), Image.NEAREST).save('v-r2-big.png')


if __name__ == '__main__':
    main()
