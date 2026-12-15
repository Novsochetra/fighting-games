"""The four Banteay Srei tile kits as the tile drawer's atlases, `kit-<kit>.png`, 128 x 128, 16 x 16
cells (src/render/tiles/tile-cells.js):

    0 top x8 (walk line on row 0)             4 under x6, underL, underR
    1 fill x8 (course 1 in 0-3, 2 in 4-7)     5 hang x8 (two left empty)
    2 deep x8                                 6 half x4, ledgeL, ledgeM x2, ledgeR
    3 capL, capR, faceL x2, faceR x2, innerL, innerR          7 back x8

    bs-moat     the laterite causeway: dry-grass kerb, laterite blocks, roots and weed under it
    bs-wall     the enclosure wall: rose coping, rose-red courses, teal shade
    bs-burn     the galleries: scorched slabs, sooted courses, charred beam ends and soot drips
    bs-terrace  the terraces and the court: lotus moulding, smooth rose-red blocks, stone teeth

The sun is on the right: right faces and right cap ends lit warm, left ones in deep teal.
"""
from PIL import Image

import bs_cells as c
from bs_art import fold, guard, save
import kit_cells as cells

CLOSING = ['below', 'all', 'all', 'all', 'above', None, 'below', 'all']
OPEN = {(6, 0), (6, 1), (6, 2), (6, 3)}


def atlas(rows):
    sheet = Image.new('RGBA', (128, 128))
    for y, row in enumerate(rows):
        assert len(row) == 8, (y, len(row))
        for x, cell in enumerate(row):
            mode = None if (y, x) in OPEN else CLOSING[y]
            sheet.paste(cells.closed(cell, mode) if mode else cell.convert('RGBA'), (x * 16, y * 16))

    return guard(fold(sheet, 48))


def mean_colour(cells_):
    import numpy as np

    values = np.concatenate([np.asarray(cell.convert('RGBA')).reshape(-1, 4) for cell in cells_])

    return tuple(values[values[:, 3] > 0][:, :3].mean(axis=0))


def assembled(tops, fill, deep, unders, look, back, hang):
    shade, sun, line = look['shade'], look['sun'], look['line']
    tops = [c.walk_line(top, line) for top in tops]
    ends = c.caps(tops, shade, sun) + c.faces(fill, shade, sun) + c.inner(tops[0])
    fill, deep = c.varied(fill, deep, mean_colour(deep))

    return atlas([tops, fill, deep, ends, unders, hang, c.halves(tops) + c.ledges(tops, unders), back])


TEAL = (22, 50, 60)
BACK_TEAL = (30, 58, 66)


def back_wall(gain=0.7, share=0.2):
    return c.toned(c.texture('bs-tile-backwall', 102), BACK_TEAL, share, gain)


def moat():
    look = {'shade': TEAL, 'sun': (255, 182, 112), 'line': [(236, 178, 96), (186, 112, 58)]}
    tops = c.tops_from(c.band_of('bs-tile-moat-top', 98))
    tops = c.toned(tops, (170, 92, 58), 0.18)
    blocks = c.texture('bs-tile-moat-fill', 102)
    blocks = c.toned(c.flat(blocks, 0.3), (92, 50, 40), 0.22, 0.86)
    fill = blocks[:4] + c.running_bond(blocks)[:4]
    deep = c.toned(blocks, TEAL, 0.32, 0.8)
    unders = c.under_cells('bs-tile-moat-under', 98)
    hang = c.hangs(20, [(64, 70, 40), (52, 58, 34), (40, 44, 30)])

    return assembled(tops, fill, deep, unders, look, back_wall(), hang)


def body(band, rows, count=8):
    top = c.surface(band) + rows

    return cells.band_cells(band, top, count)


def wall():
    look = {'shade': TEAL, 'sun': (255, 196, 132), 'line': [(248, 170, 128), (196, 104, 80)]}
    band = c.band_of('bs-tile-wall-top', 112)
    tops = c.toned(c.tops_from(band), (196, 96, 70), 0.22, 1.12)
    blocks = c.toned(c.texture('bs-tile-terrace-fill', 106), (150, 70, 56), 0.3, 0.86)
    fill = blocks[:4] + c.running_bond(blocks)[:4]
    deep = c.toned(blocks, TEAL, 0.3, 0.78)
    unders = c.toned(c.under_cells('bs-tile-moat-under', 98), (120, 60, 52), 0.2)
    hang = c.hangs(40, [(110, 96, 52), (84, 74, 44), (58, 52, 38)])

    return assembled(tops, fill, deep, unders, look, back_wall(), hang)


SOOT = (46, 30, 30)


def burn():
    look = {'shade': (34, 30, 38), 'sun': (255, 150, 72), 'line': [(236, 140, 92), (150, 70, 52)]}
    band = c.band_of('bs-tile-burn-top', 105)
    tops = c.toned(c.tops_from(band), SOOT, 0.22, 0.95)
    courses = c.toned(c.flat(body(band, 16), 0.25), SOOT, 0.38, 0.86)
    fill = courses[:4] + c.running_bond(courses)[:4]
    deep = c.toned(courses, SOOT, 0.58, 0.7)
    unders = c.toned(c.under_cells('bs-tile-burn-under', 98), SOOT, 0.25)
    hang = c.hangs(60, [(40, 28, 28), (30, 22, 24), (22, 18, 20)], kind='drip')

    return assembled(tops, fill, deep, unders, look, c.toned(c.texture('bs-tile-backwall', 102), (64, 38, 32), 0.45, 0.62), hang)


def terrace():
    look = {'shade': TEAL, 'sun': (255, 224, 156), 'line': [(255, 210, 150), (214, 132, 92)]}
    band = c.band_of('bs-tile-terrace-top', 71)
    tops = c.tops_from(band, lift=0)
    blocks = c.flat(c.texture('bs-tile-terrace-fill', 106), 0.2)
    fill = blocks[:4] + c.running_bond(blocks)[:4]
    deep = c.toned(blocks, TEAL, 0.3, 0.8)
    unders = c.under_cells('bs-tile-terrace-under', 98)
    hang = c.hangs(80, [(150, 128, 70), (116, 98, 56), (84, 72, 46)])

    return assembled(tops, fill, deep, unders, look, back_wall(), hang)


KITS = {'bs-moat': moat, 'bs-wall': wall, 'bs-burn': burn, 'bs-terrace': terrace}

if __name__ == '__main__':
    import sys

    for name in sys.argv[1:] or KITS:
        save(KITS[name](), f'kit-{name}.png')
        print(name)
