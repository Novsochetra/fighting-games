"""Batch 2: Koh Ker's four ground kits, each as one painting of a rounded block cut 3 x 3.

Batch 1 painted every kit as six to eight strips (top, caps, fill, under, face, ledges, steps) that
never agreed on colour, light or stone size, and the ramps in `kk_kits.py` could only pull them
part of the way together. A block sheet is one painting, so every cell cut from it shares one
palette, one light and one stone size. The words follow Phnom Da's `tile_blocks`
(concepts/stages/phnom-da/scripts/batch_parts/common.py); the light and the materials are Koh Ker's
own, from batch 1. Writes batch2.json beside it: `python3 kk_blocks_batch.py`.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
WIDESCREEN = '16:9 (Widescreen)'
# mission 17's block sheets take their own range, as missions 20 to 27 took 20171 and on
FIRST_SEED = 17001

# a block sheet is not called a tileset or a sheet: those words bring grid lines and labels
SHEET_OPENING = (
    'pixel art terrain pieces for a side-scrolling platform game, one single painting, straight side view at eye '
    'level, flat with no perspective, only the front faces are visible and the top surfaces are not visible'
)
SHEET_END = (
    'no ladders, no flags, no signs, no symbols, no people, no text, no fog, no mist, no rain, no glow, no pink, '
    'no purple, no black areas, clear readable details, dark outlines'
)
GREEN = 'olive and deep leaf green and no bright emerald green'

L_ROAD = 'soft green-gold morning sunlight slanting from the upper left with cool blue-green shadows on the right sides and undersides'
L_MOAT = 'bright warm late morning sunlight from the upper left with cool teal-blue shadows on the right sides and undersides'
L_TIER = 'hard white-gold midday sunlight from high on the upper left with short cool teal-blue shadows on the right sides and undersides'
L_TOP = 'fierce white-gold storm light from the upper left with a hot pale gold rim on the left edges and deep teal-slate shadows on the right sides and undersides'

# one palette a kit, the ramps `kk_kits.py` folds it to (KIT_RAMPS), said in words
KITS = {
    'road': {
        'light': L_ROAD,
        'pal': 'rust-red laterite earth, warm red-brown, straw gold and olive leaf green, the deepest shade a deep teal-blue and not black',
        'place': 'a jungle road cut through laterite earth',
        'ground': 'packed rust-red laterite earth',
        'rim': 'a thick soft bumpy rim of rounded laterite lumps and pebbles bound with thin tree roots',
        'fill': 'packed rust-red earth with small pebbles and thin pale roots of one size scattered evenly',
        'one_size': 'the lumps, the pebbles and the roots',
        'lip': 'a low mat of short dry grass, fallen leaves in rust and straw gold and a few tiny ferns, hanging a few pixels down its front',
        'fringe': 'tree roots of different lengths, pale root hairs, small clods of laterite and two small pale mushrooms',
    },
    'moat': {
        'light': L_MOAT,
        'pal': 'rust-red laterite, honey-buff sandstone, olive moss green and teal-blue joints, the deepest shade a deep teal and not black',
        'place': 'the causeway wall of an ancient Khmer temple moat',
        'ground': 'laterite masonry',
        'rim': 'a thick smooth rounded rim of worn honey-buff sandstone kerb blocks with olive moss in their joints',
        'fill': 'square rust-red laterite blocks of one size in level courses with fine teal-blue joints, pitted all over with small round holes',
        'one_size': 'the laterite blocks and the kerb stones',
        'lip': 'a pale honey-buff sandstone kerb slab with a rounded moulded front hanging a few pixels down, a little moss and a few fallen leaves on it',
        'fringe': 'short broken laterite teeth of different lengths, beards of olive moss and thin hanging roots',
    },
    'tier': {
        'light': L_TIER,
        'pal': 'honey-buff sandstone, warm earth brown, straw gold and olive leaf green, the deepest shade a deep teal-blue and not black',
        'place': 'a tier of an ancient Khmer stepped pyramid overgrown by the jungle',
        'ground': 'sandstone masonry',
        'rim': 'a thick chunky rim of big worn honey-buff sandstone blocks with rounded edges and thin fig roots over them',
        'fill': 'square honey-buff sandstone blocks of one size in level courses with fine teal-blue joints and a few faint charcoal lichen streaks',
        'one_size': 'the sandstone blocks',
        'lip': 'a moulded sandstone cornice overgrown with a thin mat of grass, small ferns and fallen leaves hanging a few pixels down its front',
        'fringe': 'crumbling stone teeth of different lengths, hanging fig roots, a loop of liana and small ferns',
    },
    'top': {
        'light': L_TOP,
        'pal': 'bleached pale buff sandstone, warm grey, slate blue and dry straw, the deepest shade a deep teal-slate and not black',
        'place': 'the wind-worn top of an ancient Khmer stepped pyramid',
        'ground': 'bleached sandstone masonry',
        'rim': 'a thick smooth rounded rim of big wind-worn bleached sandstone blocks with pale grey lichen crusts',
        'fill': 'square bleached pale buff sandstone blocks of one size in level courses with fine teal-slate joints and thin faint rain streaks',
        'one_size': 'the sandstone blocks',
        'lip': 'a bare chipped moulded sandstone cornice with a few tufts of dry straw grass bent to the left and pale lichen, hanging a few pixels down its front',
        'fringe': 'broken stone teeth of different lengths, a small mud swift\'s nest and a tuft of dry grass bent to the left',
    },
}


def block_pieces(words):
    return [
        f'one big solid square block of {words["ground"]}, as wide as it is tall, with the same rim all the way round '
        f'it on all four sides, {words["rim"]}, its four corners rounded like a worn pebble, and its whole inside '
        f'filled evenly with {words["fill"]}, quiet and low in contrast, with no big feature in the middle',
        'beside it a square frame of the same ground, the same size as the block, a ring whose wall is one third as '
        'thick as the frame is wide round a square hole of flat magenta, with the same rim round its outside and '
        'round the hole',
        'a flat level bar of the same ground three times as wide as it is tall, with the same rim all round it',
        'one small single square block of the same ground, a third as wide as the big block, with the same rim all '
        'round it',
        f'alone on the magenta, one long straight level strip of what lies on top of this ground, {words["lip"]}, '
        f'with a rounded end at each side',
        f'alone on the magenta, one long straight level strip of what hangs under this ground, cut straight and flat '
        f'along its top: {words["fringe"]}',
    ]


def block_sheet(kit):
    words = KITS[kit]
    pieces = block_pieces(words)

    return (
        f'{SHEET_OPENING}, the ground of {words["place"]} as {len(pieces)} separate pieces set well apart with wide gaps of flat '
        f'magenta between them, the square and the flat pieces in the upper part of the picture and the long strips '
        f'one above the other along the lower part, every piece in the same colours, the same light and the same '
        f'style: {"; ".join(pieces)}; the rim is the same thickness and has the same rounding on every piece, '
        f'{words["one_size"]} are the same size on every piece, the inside is evenly patterned so that it repeats, '
        f'the sides are straight and the tops are level between the rounded corners, all of it in one palette of '
        f'{words["pal"]}, lit by {words["light"]}, {GREEN}, nothing standing on any piece, no water painted, nothing '
        f'touching the edges of the picture, {SHEET_END}'
    )


def jobs():
    out = []
    for kit in KITS:
        for twin in ('', '-b'):
            out.append({
                'name': f'kk-tile-{kit}-blocks{twin}',
                'seed': FIRST_SEED + len(out),
                'ratio': WIDESCREEN,
                'magenta': True,
                'text': block_sheet(kit),
            })

    return out


if __name__ == '__main__':
    (HERE / 'batch2.json').write_text(json.dumps(jobs(), indent=2, ensure_ascii=False) + '\n')
