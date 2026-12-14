"""The five Koh Rong tile kits (`kr-beach`, `kr-village`, `kr-pier`, `kr-hill`, `kr-ship`) in the
tile drawer's atlas (`kit-<kit>.png`, Bokor's layout, `bk_tiles.py`). The light is from the upper
RIGHT: a run's right end and its right faces are lit, the left ones in deep teal shade. The decks
over the sea are opaque too: piles and braces over the shade under the planks; the sea strip,
drawn after the ground, hides them under the waterline.
"""
import numpy as np
from PIL import Image

import bk_cells
import kit_cells as cells
from bk_tiles import BLOCK, atlas_of, top_cells
from kr_cut import AIR, OUT, array, keyed, picture, resized, trimmed
from kr_deck_cells import deck_rows
from ramps import rgb

SHADE = '#14303a'
# the walk line's two rows and a lit face's edge, per kit
EDGES = {
    'beach': ('#fbeac4', '#e9c992', '#f6d6a2'),
    'hill': ('#7fb09a', '#3f7462', '#9ab8c0'),
}


def soft_edge(cell, side, colour, gain=1.0):
    # the end of a run: its outer column takes half the light or shade, the next a quarter
    values = array(cell)
    values[..., :3] *= gain
    order = (0, 1) if side == 'left' else (BLOCK - 1, BLOCK - 2)
    for x, share in zip(order, (0.5, 0.25)):
        values[:, x, :3] += (np.array(rgb(colour)) - values[:, x, :3]) * share

    return picture(np.clip(values, 0, 255))


def flipped_caps(tops, lit, shade=SHADE):
    return [soft_edge(tops[0], 'left', shade, gain=0.85), soft_edge(tops[1], 'right', lit)]


def flipped_faces(fill, lit, shade=SHADE):
    return [soft_edge(cell, 'left', shade, gain=0.78) for cell in fill[:2]] + [
        soft_edge(cell, 'right', lit, gain=1.04) for cell in fill[2:4]
    ]


def evened(row):
    # every cell moved to the row's mean colour, so cells laid in any order meet without a step
    values = [array(cell) for cell in row]
    target = np.mean([v[..., :3].reshape(-1, 3).mean(axis=0) for v in values], axis=0)
    out = []
    for v in values:
        v[..., :3] += target - v[..., :3].reshape(-1, 3).mean(axis=0)
        out.append(picture(np.clip(v, 0, 255)))

    return out


def darker(row, factor, colour=SHADE):
    return cells.shaded(row, factor, colour, 0.2)


def assembled(tops, body, unders, air, edge, back=None, hangs=None, ends=None):
    fill, deep = body
    tops = [bk_cells.lit_line(top, edge[:2]) for top in tops]
    halves = [cells.tread(top) for top in tops[:4]]
    ledges = [cells.built_ledge(top, low) for top, low in zip(tops[:4], unders)]
    back = back or darker(deep, 0.55)
    ends = ends or [*flipped_caps(tops, edge[2]), *flipped_faces(fill, edge[2]), *cells.inner(tops[0])[::-1]]
    hangs = hangs or bk_cells.hangs(len(tops))

    return atlas_of([tops, fill, deep, ends, unders, hangs, halves + ledges, back], air)


def sand_tones(body):
    # four sand tones from the strip's own body, darkest to lightest
    values = array(body)
    solid = values[values[..., 3] > 0][:, :3]
    order = np.argsort(solid.mean(axis=1))

    return [solid[order[int(len(order) * share)]] for share in (0.15, 0.4, 0.65, 0.85)]


def sand_cell(tones, seed):
    # layered sand: soft wavy strata of the four tones, dithered where they meet, no dots
    rng = np.random.default_rng(seed)
    ys, xs = np.mgrid[0:BLOCK, 0:BLOCK]
    phase, tilt = rng.uniform(0, 6.28), rng.uniform(-0.15, 0.15)
    level = ys + 1.1 * np.sin(xs * 0.2 + phase) + tilt * xs + rng.random((BLOCK, BLOCK)) * 2.2
    index = np.clip((level / 7).astype(int) % 2 + 1 + (rng.random((BLOCK, BLOCK)) > 0.93), 1, 3)
    index[(level % 7) < 0.7] = 0
    values = np.zeros((BLOCK, BLOCK, 4))
    for i, tone in enumerate(tones):
        values[index == i, :3] = tone
    values[..., 3] = 255

    return picture(values)


def beach():
    band, surface, tops = top_cells('kr-tile-beach-top', 102)
    body = cells.body_of(band, surface)
    tones = sand_tones(body)
    plain = [sand_cell(tones, seed) for seed in range(8)]
    # plain strata only: a find in every other cell lay in a level row, a mark every 32 px (round 3)
    fill = plain
    deep = [sand_cell([tone * np.array([0.84, 0.78, 0.72]) for tone in tones], seed) for seed in range(10, 18)]
    unders = cells.under_row('kr-tile-beach-under', 102, body)

    # only a few short roots hang under the overhangs; half the cells hang nothing
    hangs = root_hangs('kr-tile-beach-under', 102, body)[:4] + [Image.new('RGBA', (BLOCK, BLOCK))] * 4

    return assembled(tops, (fill, deep), unders, AIR['beach'], EDGES['beach'], hangs=hangs)


def root_hangs(name, pitch, body):
    return cells.repeat_to(cells.hang_below(name, pitch, body)[:6], 6) + [Image.new('RGBA', (BLOCK, BLOCK))] * 2


def hill():
    import kr_wall

    band, surface, tops = top_cells('kr-tile-hill-top', 96)
    body = cells.body_of(band, surface)
    # the moss tops stand on a wall drawn stone by stone (kr_wall.py): small stones under the
    # moss, bigger ones lower, a footing of the biggest; pieces two cells wide that join in any order
    tops = [kr_wall.topped(top, seed) for seed, top in enumerate(tops)]
    fill = kr_wall.course_cells('fill1', list(range(4))) + kr_wall.course_cells('fill2', list(range(10, 14)))
    deep = kr_wall.course_cells('deep', list(range(20, 28)), 0.82, sparse=True)
    unders = cells.under_row('kr-tile-hill-under', 96, body)
    shade_face = [kr_wall.quoin(seed, 'left') for seed in (40, 41)]
    lit_face = [kr_wall.quoin(seed, 'right') for seed in (42, 43)]
    ends = [*flipped_caps(tops, EDGES['hill'][2]), *shade_face, *lit_face, *cells.inner(tops[0])[::-1]]

    return assembled(tops, (fill, deep), unders, AIR['hill'], EDGES['hill'], hangs=root_hangs('kr-tile-hill-under', 96, body), ends=ends)


def village():
    tops, fill, deep, unders = deck_rows('village')

    return assembled(tops, (fill, deep), unders, AIR['village'], ('#b8ccd0', '#7c9aa2', '#a8c4cc'), hangs=deck_hangs('kr-tile-village-under'))


def pier():
    tops, fill, deep, unders = deck_rows('pier')

    return assembled(tops, (fill, deep), unders, AIR['pier'], ('#d8c8a8', '#a88a64', '#b0c8d0'), hangs=deck_hangs('kr-tile-village-under'))


# the hull's paint: tarred plank tones dark to light, the wale's, the rail cap's, a bolt's
HULL = {
    'planks': [(46, 32, 28), (74, 50, 38), (98, 68, 48), (122, 86, 58)],
    'seam': (24, 18, 20),
    'wale': [(30, 26, 30), (58, 48, 46), (138, 112, 86)],
    'cap': [(150, 190, 204), (72, 108, 124)],
    'teal': (44, 92, 100),
    'bolt': (168, 150, 120),
}


# each strake keeps one tone the hull's whole length (round 3: tones picked cell by cell showed the
# tile grid as patches): the tone is the strake's own, by its row
# two tones a pair of strakes, so a run's courses set half a block lower (the stern's steps, the
# hatch's well) still match the run beside it (round 4, row 23)
STRAKE_TONES = (2, 1, 2, 1)


def planks(seed, dark=1.0, teal_row=None):
    # a hull's strakes edge-on: planks 4 rows tall, a seam under each, a butt joint seldom and
    # never near a cell's side, so the strakes run long
    rng = np.random.default_rng(seed)
    values = np.zeros((BLOCK, BLOCK, 4))
    values[..., 3] = 255
    for row in range(0, BLOCK, 4):
        tone = HULL['teal'] if row == teal_row else HULL['planks'][STRAKE_TONES[row // 4]]
        values[row:row + 3, :, :3] = np.array(tone) * dark
        values[row, :, :3] = np.minimum(np.array(tone) * dark * 1.16, 255)
        values[row + 3, :, :3] = HULL['seam']
        if rng.random() < 0.22:
            butt = int(rng.integers(4, BLOCK - 4))
            values[row:row + 3, butt, :3] = HULL['seam']
            values[row:row + 3, butt + 1, :3] = np.minimum(np.array(tone) * dark * 1.2, 255)
        if rng.random() < 0.2:
            values[row + 1, int(rng.integers(3, BLOCK - 3)), :3] = HULL['bolt']

    return picture(values)


def hull_top(seed):
    # the deck's edge: the rail cap's two moonlit rows, the dark wale with its lit lip, then planks
    cell = array(planks(seed))
    cell[0, :, :3], cell[1, :, :3] = HULL['cap']
    cell[2:6, :, :3] = HULL['wale'][0]
    cell[2, :, :3] = HULL['wale'][2]
    cell[3, :, :3] = HULL['wale'][1]

    return picture(cell)


def ship():
    tops = [hull_top(seed) for seed in range(8)]
    fill = [planks(seed + 10, teal_row=8) for seed in range(8)]
    deep = [planks(seed + 20) for seed in range(8)]
    unders = [planks(seed + 30, 0.6) for seed in range(6)]
    unders += [cells.rounded(unders[0], 'left', 6), cells.rounded(unders[1], 'right', 6)]
    # the hull's two ends curve in under the rail, the left in shade, the right moonlit
    ends = [cells.rounded(soft_edge(tops[0], 'left', SHADE, 0.8), 'left', 6), cells.rounded(soft_edge(tops[1], 'right', '#b0c8d0'), 'right', 6),
            *[cells.rounded(cell, 'left', 6) for cell in flipped_faces(fill, '#b0c8d0')[:2]],
            *[cells.rounded(cell, 'right', 6) for cell in flipped_faces(fill, '#b0c8d0')[2:]], *cells.inner(tops[0])[::-1]]

    nothing = [Image.new('RGBA', (BLOCK, BLOCK))] * 8

    return assembled(tops, (fill, deep), unders, AIR['cove'], ('#96bccb', '#48707f', '#b0c8d0'), ends=ends, hangs=nothing)


def deck_hangs(name):
    # rope loops, floats and dried fish from the village's underside, under every deck
    band = trimmed(resized(keyed(name), BLOCK / 64))
    alpha = np.asarray(band.getchannel('A')) > 0
    top = max(y for y in range(band.height) if alpha[y].mean() >= 0.9) + 1
    out = cells.band_cells(band, top, 6, wrap=True)

    return out + [Image.new('RGBA', (BLOCK, BLOCK))] * 2


KITS = {'kr-beach': beach, 'kr-village': village, 'kr-pier': pier, 'kr-hill': hill, 'kr-ship': ship}


def kits():
    return {name: make() for name, make in KITS.items()}
