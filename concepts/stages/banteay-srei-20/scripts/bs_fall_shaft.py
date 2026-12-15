"""Round 2, the fall: what he falls past is no longer only the kit's courses. The gate's foundations
now carry broken floors jutting from both sides (the wall kit's own paving, roots under them,
rubble on them), thick root clusters, a broken opening with the galleries' fire behind it, and end
in the galleries' carved ceiling, its broken underside lit from the fires below, instead of
thinning into the smoke over open sky. The burning beams that fall with him are the charred beam
with its glowing cracks and flames (`beam-falling`), in a dithered ember glow, not black bars.

    fall-shaft    384 x 684 (RGB)
    fall-debris   384 x 300
"""
import numpy as np
from PIL import Image

from bs_art import array, black_fx, dithered_alpha, fold, guard, keyed, picture, pieces, resized, save, trimmed
from bs_cut import OUT, painting
from bs_rides import (SMOKE_TOP, broken_courses, carved_courses, column_ramp, grit, hanging_roots, shaded_left,
                      toward, vignette)

KIT = OUT / 'kit-bs-wall.png'
FLOORS = ((140, 'left', 96), (284, 'right', 120), (430, 'left', 136), (540, 'right', 88))
CEILING = 30
SLAB = 44


def kit_cells(row, rows=16):
    kit = Image.open(KIT).convert('RGBA')

    return [kit.crop((x * 16, row * 16, x * 16 + 16, row * 16 + rows)) for x in range(8)]


def broken_floor(length, side, seed):
    # a slab of the gate's paving snapped off: its top and its underside with the roots, the free
    # end broken row by row, rubble lying on it
    rng = np.random.default_rng(seed)
    tops, faces, unders = kit_cells(0), kit_cells(1), kit_cells(4)
    out = Image.new('RGBA', (length, SLAB))
    for i, x in enumerate(range(0, length, 16)):
        out.alpha_composite(tops[(i * 3 + seed) % 8], (x, 0))
        out.alpha_composite(faces[(i * 5 + seed) % 8], (x, 16))
        out.alpha_composite(unders[(i * 7 + seed) % 8], (x, 28))

    values = array(out)
    for y in range(SLAB):
        cut = int(rng.integers(0, 5)) + y // 2
        values[y, length - cut:] = 0

    slab = picture(values)

    return slab if side == 'left' else slab.transpose(Image.Transpose.FLIP_LEFT_RIGHT)


def shadow_under(out, box, rows=12):
    left, top, right = box
    values = array(out)
    for i in range(rows):
        values[top + i, left:right, :3] *= 0.45 + 0.55 * i / rows

    out.paste(picture(values))


def floors(out):
    for i, (y, side, length) in enumerate(FLOORS):
        slab = broken_floor(length, side, i + 3)
        x = 0 if side == 'left' else 384 - length
        shadow_under(out, (x, y + SLAB - 4, x + length))
        out.alpha_composite(slab, (x, y))


def thick_roots(out, seed=21):
    # clusters of roots three pixels thick hanging from under each floor and from the top
    rng = np.random.default_rng(seed)
    values = array(out)
    starts = [(int(rng.integers(4, 60)), 0) for _ in range(3)]
    for y, side, length in FLOORS:
        base = 0 if side == 'left' else 384 - length
        starts += [(base + int(rng.integers(6, length - 24)), y + SLAB - 2) for _ in range(3)]

    for x, y0 in starts:
        for y in range(y0, min(683, y0 + int(rng.integers(40, 110)))):
            values[y, x:x + 3, :3] = (30, 22, 18)
            values[y, min(383, x + 3), :3] = (150, 120, 70)
            x = int(np.clip(x + rng.integers(-1, 2) * (rng.random() < 0.3), 1, 379))

    out.paste(picture(values))


def fire_opening(out, box=(236, 370, 300, 430)):
    # a broken window into the burning hall: dark inside, the fire's light rising from its sill,
    # flames standing on it, its lips dark on the left and lit on the right
    left, top, right, bottom = box
    values = array(out)
    rows = np.linspace(0, 1, bottom - top)[:, None] ** 1.6
    values[top:bottom, left:right, :3] = (np.array((34, 14, 12)) * (1 - rows) + np.array((236, 112, 44)) * rows)[:, None, :]
    values[top:bottom, left:left + 3, :3] = (24, 14, 14)
    values[top:bottom, right - 2:right, :3] = (236, 150, 96)
    values[top:top + 3, left:right, :3] = (40, 22, 20)
    # its edges broken: stones still standing into the hole here and there
    rng = np.random.default_rng(14)
    for y in range(top, bottom, 4):
        values[y:y + 4, left:left + int(rng.integers(0, 7)), :3] = values[y:y + 4, left - 4:left - 3, :3]
    for x in range(left, right, 4):
        values[top:top + int(rng.integers(0, 8)), x:x + 4, :3] = values[top - 4:top - 3, x:x + 4, :3]

    out.paste(picture(values))
    flames = [trimmed(resized(image, 16 / image.height)) for _, image in pieces(black_fx('bs-fx-flame-small').convert('RGBA'), join=6)[:3]]
    for i, x in enumerate(range(left + 6, right - 12, 18)):
        out.alpha_composite(flames[i % 3], (x, bottom - flames[i % 3].height))


def ceiling(out, seed=8):
    # the galleries' vault at the shaft's foot: a carved course, its underside broken into the
    # smoke and lit orange by the fires under it
    rng = np.random.default_rng(seed)
    carved = [image for _, image in pieces(keyed('bs-tile-blocks-carved'), join=4)]
    block = toward(trimmed(resized(carved[1], size=(16, 16))), (90, 40, 34), 0.3)
    top = out.height - CEILING
    for x in range(0, 384, 16):
        out.alpha_composite(block, (x, top))

    values = array(out)
    values[top + 16:, :, :3] = (70, 34, 28)
    for x in range(384):
        drop = 16 + int(rng.integers(2, 12))
        values[top + drop:, x, :3] = SMOKE_TOP
        values[top + drop - 1, x, :3] = (226, 120, 56)

    out.paste(picture(values))


def fall_shaft():
    stone = painting('bs-tile-terrace-fill').convert('RGBA').resize((154, 154), Image.Resampling.LANCZOS)
    stone = toward(stone, (96, 46, 40), 0.35)
    out = Image.new('RGBA', (384, 684), SMOKE_TOP + (255,))
    for row, y in enumerate(range(0, 684, 16)):
        for x in range(-((row % 2) * 8), 384, 154):
            out.paste(stone.crop((0, (row * 16) % 144, 154, (row * 16) % 144 + 16)), (x, y))

    carved_courses(out)
    broken_courses(out)
    shaded_left(out)
    hanging_roots(out)
    floors(out)
    thick_roots(out)
    out = column_ramp(out, (110, 58, 52), 0.25, (200, 90, 36), 0.6)
    out = vignette(out)
    fire_opening(out)
    ceiling(out)

    return guard(fold(out, 56)).convert('RGB')


def burning_beam(scale, flip):
    beam = Image.open(OUT / 'dress' / 'beam-falling.png').convert('RGBA')
    beam = beam.resize((round(beam.width * scale), round(beam.height * scale)), Image.Resampling.NEAREST)
    beam = beam.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if flip else beam
    glow = Image.new('RGBA', (beam.width + 12, beam.height + 12))
    ys, xs = np.mgrid[0:glow.height, 0:glow.width]
    cover = np.clip(1 - np.hypot((xs - glow.width / 2) / (glow.width / 2), (ys - glow.height / 2) / (glow.height / 2)), 0, 1)
    halo = np.dstack([np.broadcast_to(np.array((255, 130, 50.0)), cover.shape + (3,)), cover * 120])
    glow.alpha_composite(dithered_alpha(picture(halo), levels=(0, 50, 100)))
    glow.alpha_composite(beam, (6, 6))

    return glow


def fall_debris():
    rubble = [image for _, image in pieces(keyed('bs-tile-rubble'), join=6)]
    picks = [(burning_beam(1.0, False), 40, 30), (burning_beam(1.4, True), 230, 96), (burning_beam(1.0, True), 150, 200),
             (trimmed(resized(rubble[0], 0.1)), 300, 230), (trimmed(resized(rubble[4], 0.12)), 60, 250),
             (trimmed(resized(rubble[2], 0.1)), 330, 140)]
    out = Image.new('RGBA', (384, 300))
    for image, x, y in picks:
        out.alpha_composite(image, (x, y))

    return guard(fold(grit(out), 40))


if __name__ == '__main__':
    save(fall_shaft(), 'fall-shaft.png')
    save(fall_debris(), 'fall-debris.png')
    print('fall-shaft, fall-debris')
