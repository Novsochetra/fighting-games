"""Koh Ker's stairs built as stairs, the nose pieces over the risers, the stepped end of the
Moat's masonry, and the tunnel's one roof slab (a deck). Everything is cut from the exported kit
atlases, so it is the wall's own stone.
Writes `out/dress/`, `out/decks/` and `review/stairs.png`.
"""
import json

from PIL import Image, ImageDraw

from kk_dress import OUT, REVIEW, contact
from kk_paths import DECKS
from kk_ramps import RAMPS, rgb
from kk_under import CELL, SHADE, cells, toned, wall

TIMBER = [rgb(colour) for colour in RAMPS['timber']]

def lip(kit, width, rows=6):
    # the kit's own lip stone, as long as asked, its cells in turn
    out = Image.new('RGBA', (width, rows))
    for x in range(0, width, CELL):
        out.alpha_composite(cells(kit, 0)[(x // CELL) * 3 % 8].crop((0, 0, CELL, rows)), (x, 0))

    return out


def stair(kit, treads, tread, riser, seed=0):
    # a stair rising to the right, built as one body: its courses run on unbroken under the steps,
    # each tread has the kit's lip as a nosing that stands 1 px proud of its riser, each riser is
    # lit (it faces the sun on the left), and a line of shade lies under every nosing
    width, height = treads * tread, treads * riser
    body = wall(kit, width, height + CELL, seed).crop((0, 0, width, height))
    out = Image.new('RGBA', (width + 1, height))
    for i in range(treads):
        top = height - (i + 1) * riser
        step = body.crop((i * tread, top, (i + 1) * tread, height))
        out.alpha_composite(step, (i * tread + 1, top))
        out.alpha_composite(toned(step.crop((0, 0, 2, riser)), 1.2), (i * tread + 1, top))
        out.alpha_composite(lip(kit, tread + 1, min(4, riser)), (i * tread, top))
        if riser > 5:
            # the shade under the nosing is solid paint (a see-through line showed what lay behind)
            under = toned(step.crop((0, 4, tread, 5)), 0.72, SHADE, 0.2)
            out.alpha_composite(under, (i * tread + 1, top + 4))

    return out


def roof_slab(kit, width):
    # one slab of paving left over a hole: the kit's lip, then its own underside course with its
    # teeth; its two ends are broken, not cut
    out = Image.new('RGBA', (width, 6 + CELL))
    for x in range(0, width, CELL):
        out.alpha_composite(cells(kit, 4)[(x // CELL) % 6], (x, 6))
        out.alpha_composite(cells(kit, 0)[(x // CELL) * 3 % 8].crop((0, 0, CELL, 6)), (x, 0))
    draw = ImageDraw.Draw(out)
    for x0, x1, y0 in ((0, 2, 9), (0, 4, 15), (width - 2, width, 9), (width - 4, width, 15)):
        draw.rectangle((x0, y0, x1 - 1, 6 + CELL), fill=(0, 0, 0, 0))

    return out


def nose(kit, side, root=False):
    # the end of a lip over a riser: the lip carried 2 px past the riser's face with shade under
    # it, and on the earth road a root end curling down from it
    out = Image.new('RGBA', (8, 12))
    out.alpha_composite(cells(kit, 0)[1].crop((0, 0, 8, 6)), (0, 0))
    draw = ImageDraw.Draw(out)
    draw.rectangle((0, 3, 1, 5), fill=(0, 0, 0, 0))
    draw.line((2, 6, 7, 6), fill=(*SHADE, 120))
    if root:
        for x, y in ((1, 3), (1, 4), (2, 5), (2, 6), (2, 7), (3, 8), (3, 9), (2, 10)):
            draw.point((x, y), fill=(*TIMBER[2 if y < 7 else 1], 255))
        draw.point((3, 6), fill=(*TIMBER[3], 255))

    return out if side == 'l' else out.transpose(Image.Transpose.FLIP_LEFT_RIGHT)


def step_cap(kit, steps=3):
    # where built masonry ends against earth: it steps down to the left, each step with its kerb
    width, height = steps * CELL, steps * CELL
    body = wall(kit, width, height, 9)
    out = Image.new('RGBA', (width, height))
    for i in range(steps):
        top = (steps - 1 - i) * CELL
        out.alpha_composite(body.crop((i * CELL, top, (i + 1) * CELL, height)), (i * CELL, top))
        out.alpha_composite(cells(kit, 0)[i * 3 % 8].crop((0, 0, CELL, 6)), (i * CELL, top))
        out.alpha_composite(toned(body.crop((i * CELL, top + 6, i * CELL + 2, height)), 1.2), (i * CELL, top + 6))

    return out


def main():
    made = {
        'tier-stair': stair('kk-tier', 4, 16, 16, 2),
        'top-stair': stair('kk-top', 6, 16, 8, 4),
        'rd-nose-l': nose('kk-road', 'l', root=True), 'rd-nose-r': nose('kk-road', 'r', root=True),
        'tier-nose-l': nose('kk-tier', 'l'), 'tier-nose-r': nose('kk-tier', 'r'),
        'top-nose-l': nose('kk-top', 'l'), 'top-nose-r': nose('kk-top', 'r'),
        'moat-nose-l': nose('kk-moat', 'l'), 'moat-nose-r': nose('kk-moat', 'r'),
        'moat-stepcap': step_cap('kk-moat'),
    }
    for name, piece in made.items():
        piece.save(OUT / f'{name}.png')

    slab = roof_slab('kk-tier', 80)
    slab.save(DECKS / 'kkRoofSlab.png')
    walks = json.loads((DECKS / 'walk.json').read_text())
    walks['kkRoofSlab'] = {'width': slab.width, 'height': slab.height, 'walk': 2}
    (DECKS / 'walk.json').write_text(json.dumps(walks, indent=2) + '\n')

    shown = {**made, 'kkRoofSlab': slab}
    contact(shown, scale=4, width=1560).save(REVIEW / 'stairs.png')
    print({name: piece.size for name, piece in shown.items()})


if __name__ == '__main__':
    main()
