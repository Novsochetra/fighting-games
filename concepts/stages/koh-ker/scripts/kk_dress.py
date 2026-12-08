"""The small things set on Koh Ker's tiles by hand, the near pieces, the covers raiders hide behind
and the hiding tell (build spec 0.7, 0.8): each cut from its sheet in reading order, scaled to its
game height in world pixels, keyed clear, folded into the mission's ramps, standing on its last row.
Writes `out/dress/<name>.png` and a contact sheet, `review/dress-sheet.png`.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'preah-vihear/scripts'))
import pv_cut  # noqa: E402
from pv_cut import despeckled, resized, sheet_pieces, trimmed  # noqa: E402

import kk_key  # noqa: E402
from kk_ramps import in_ramps  # noqa: E402

# the sheets are keyed by their own ground colour, not the game's magenta
pv_cut.keyed = kk_key.keyed
OUT = HERE.parent / 'out/dress'
REVIEW = HERE.parent / 'review'

# sheet: [(name, game height in world pixels) in reading order]; a name of None is left out
SHEETS = {
    'kk-dress-road-nature': [('rd-grass', 6), ('rd-drygrass', 16), ('rd-fern', 10), ('rd-leaves', 6), ('rd-stump', 14),
                             ('rd-pebbles', 4), ('rd-funguslog', 9), ('rd-mushrooms', 6), ('rd-orchid', 12), ('rd-anthill', 10)],
    'kk-dress-road-things': [('rd-candles', 12), ('rd-offering', 9), ('rd-pot', 9), ('rd-lamp', 8), ('rd-cookfire', 10),
                             ('rd-wheel', 14), ('rd-rope', 8), ('rd-finial', 10), ('rd-bricks', 12), ('rd-post', 16)],
    'kk-dress-moat-nature': [('mt-reeds', 18), ('mt-lotus', 12), ('mt-frog', 8), ('mt-mooring', 16), ('mt-shells', 4), ('mt-driftwood', 6),
                             ('mt-kerbstone', 8), ('mt-fishpot', 9), ('mt-spears', 16), ('mt-stone', 5), ('mt-arum', 14)],
    'kk-dress-moat-things': [('mt-feet', 12), ('mt-drum', 10), ('mt-column', 16), ('mt-bricks', 12), ('mt-colonette', 8),
                             ('mt-candles', 12), ('mt-incense', 10), ('mt-lantern', 16), ('mt-fragment', 9), ('mt-basin', 12),
                             ('mt-garland-a', 9), ('mt-garland-b', 9)],
    'kk-dress-tier-things': [('tr-mallet', 12), ('tr-prybar', 8), ('tr-chisels', 8), ('tr-rope', 12), ('tr-crate', 14),
                             ('tr-lantern', 12), ('tr-gourd', 9), ('tr-sawhorse', 14), ('tr-broom', 12), ('tr-poles', 12)],
    'kk-dress-top-nature': [('tp-grass', 12), ('tp-tuft', 7), ('tp-lichen', 5), ('tp-slab', 5), ('tp-chunk', 7), ('tp-cairn', 10),
                            ('tp-twigs', 10), ('tp-nest', 6), ('tp-bowl', 6), ('tp-lump', 8), ('tp-feather-a', 4), ('tp-feather-b', 4)],
    'kk-dress-top-things': [('tp-tarp', 12), ('tp-lantern', 12), ('tp-lantern-lit', 12), ('tp-bell', 16), ('tp-sack', 9),
                            ('tp-candles', 12), ('tp-stub', 12), ('tp-crates', 14), ('tp-chain', 6), ('tp-jar', 10)],
    'kk-summit-props': [('sm-pedestal', 30), ('sm-block', 24), ('sm-hatch', 22), ('sm-lantern', 20), ('sm-rack', 20),
                        ('sm-crate', 18), ('sm-rubble', 10), ('sm-bell', 22)],
    'kk-obstacles': [('ob-drums', 18), ('ob-barrow', 16), ('ob-stump', 16), ('ob-basin', 16)],
    'kk-road-near': [('spirit-house', 34), ('brick-stump', 44), ('lean-to', 46), ('roller-cart', 30), ('bale-sledge', 22),
                     ('fallen-trunk', 30)],
    'kk-moat-near': [('feet-pedestal', 26), ('drum-roped', 16), ('drum-stack', 36), ('doorway', 64), ('sort-table', 30),
                     ('fig-basin', 56)],
    'kk-tiers-near': [('fig-blocks', 70), ('scaffold-tower', 84), ('tripod-crane', 84), ('block-stack', 26), ('tarp-shelter', 30),
                      ('nest-stump', 36)],
    'kk-top-near': [('lattice-crane', 130), ('wicker-crate', 32), ('mast', 110), ('tarped-pedestal', 44), ('stone-planter', 28),
                    ('tool-rack', 26)],
    'kk-cover-road': [('cover-cart', 46), ('cover-shrine', 44), ('cover-mound', 56)],
    'kk-cover-road-b': [(None, 0), ('cover-bricks', 36), (None, 0)],
    'kk-cover-stone': [('cover-lintel', 40), (None, 0), ('cover-blocks', 50)],
    'kk-cover-stone-b': [(None, 0), (None, 0), ('cover-blocks-b', 44)],
    'kk-cover-camp': [('cover-stack', 40), ('cover-crate', 46), ('cover-windbreak', 56)],
}
# the tier's nature sheet has a strip of mossy stone along its top and bottom: only its two middle rows
TIER_NATURE = ('kk-dress-tier-nature', (0, 215, 1368, 560),
               [('tr-grass', 6), ('tr-fern', 8), ('tr-sapling', 10), ('tr-lichen', 6), ('tr-weed', 8), ('tr-leaves', 5),
                ('tr-hangtuft', 10), ('tr-tuft', 8), ('tr-chips', 5), ('tr-nest', 6), ('tr-moss', 6), ('tr-block', 8)])
SMALL = 24
# the small things are painted true to the hero's size and read as specks: they are set a little large
GROWN = 1.35
COLOURS_SMALL, COLOURS_BIG = 24, 40


def found_pieces(sheet, count, box):
    # pieces stand close on some sheets: join their loose specks from far to near until the sheet
    # gives as many pieces as it has names
    source = pv_cut.keyed(sheet, box)
    for join in (9, 7, 5, 4, 3, 2, 1):
        found = sheet_pieces(sheet, box, join, source)
        if len(found) == count:
            return found

    print(f'!! {sheet}: {len(found)} pieces, {count} names')

    return found


def cut(sheet, names, box=None):
    found = found_pieces(sheet, len(names), box)

    out = {}
    for (_, piece), (name, height) in zip(found, names):
        if name is None:
            continue
        tall = round(height * GROWN) if height <= 16 and sheet.startswith('kk-dress') else height
        scaled = trimmed(despeckled(resized(piece, tall / piece.height), 3))
        out[name] = in_ramps(scaled, 0.55, COLOURS_SMALL if height <= SMALL else COLOURS_BIG)

    return out


def all_pieces():
    out = {}
    for sheet, names in SHEETS.items():
        out.update(cut(sheet, names))
    sheet, box, names = TIER_NATURE
    out.update(cut(sheet, names, box))
    out.update(tell_frames())

    return out


def tell_frames():
    # the hiding tell: the leaf cape's tuft at rest, twitching and shaking (one canvas, standing on
    # its last row), the glints, and the burst as he leaps
    boxes = {'burst': (50, 40, 420, 340), 'rest': (960, 70, 1240, 345), 'twitch': (55, 420, 310, 695),
             'shake': (360, 390, 620, 695), 'glint': (695, 620, 800, 680)}
    burst, rest, twitch, shake, glint = (trimmed(pv_cut.keyed('kk-fx-ambush', box)) for box in boxes.values())
    tufts = [trimmed(resized(piece, 0.045)) for piece in (rest, twitch, shake)]
    width, height = max(tuft.width for tuft in tufts) + 2, max(tuft.height for tuft in tufts)
    strip = pv_cut.frames([in_ramps(tuft, 0.5, 16) for tuft in tufts], width, height)
    out = {f'tell-tuft-{i}': strip.crop((i * width, 0, (i + 1) * width, height)) for i in range(3)}
    out['tell-glint'] = trimmed(resized(glint, 4 / glint.height))
    out['tell-flush'] = in_ramps(trimmed(resized(burst, 22 / burst.height)), 0.5, 16)

    return out


def contact(pieces, scale=4, width=1500):
    x, y, row = 8, 8, 0
    spots = []
    for name, piece in pieces.items():
        w, h = piece.width * scale, piece.height * scale + 14
        if x + w + 8 > width:
            x, y, row = 8, y + row + 8, 0
        spots.append((name, piece, x, y))
        x, row = x + max(w, 70) + 8, max(row, h)

    sheet = Image.new('RGBA', (width, y + row + 8), (200, 214, 190, 255))
    draw = ImageDraw.Draw(sheet)
    for name, piece, x, y in spots:
        big = piece.resize((piece.width * scale, piece.height * scale), Image.Resampling.NEAREST)
        sheet.alpha_composite(big, (x, y + 12))
        draw.text((x, y), f'{name} {piece.width}x{piece.height}', fill=(20, 30, 30, 255))

    return sheet


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    REVIEW.mkdir(parents=True, exist_ok=True)
    pieces = all_pieces()
    for name, piece in pieces.items():
        piece.save(OUT / f'{name}.png')
    contact(pieces).save(REVIEW / 'dress-sheet.png')
    print(len(pieces), 'pieces')


if __name__ == '__main__':
    main()
