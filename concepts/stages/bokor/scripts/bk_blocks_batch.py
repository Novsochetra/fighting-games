"""Batch 2: Bokor's five ground kits, each as one painting of a rounded block cut 3 x 3.

Batch 1 painted every kit as two to eight strips (top, caps, fill, under, steps, ledges, face) that
never agreed on colour, light or stone size. A block sheet is one painting, so every cell cut from
it shares one palette, one light and one stone size, as Koh Ker's batch 2 does
(concepts/stages/koh-ker/scripts/kk_blocks_batch.py, whose words these follow); the light and the
materials are Bokor's own, from `batch_parts/common.py`. Writes batch2.json beside it:
`python3 bk_blocks_batch.py`.
"""
import json
from pathlib import Path

from batch_parts.common import GREEN, L_CELLAR, L_HEATH, L_HOTEL, L_ROAD, L_ROOF, R16

HERE = Path(__file__).resolve().parent
# mission 18's block sheets take their own range, as Koh Ker's took 17001 and on
FIRST_SEED = 18001

# a block sheet is not called a tileset or a sheet: those words bring grid lines and labels
SHEET_OPENING = (
    'pixel art terrain pieces for a side-scrolling platform game, one single painting, straight side view at eye '
    'level, flat with no perspective, only the front faces are visible and the top surfaces are not visible'
)
SHEET_END = (
    'no ladders, no flags, no signs, no symbols, no people, no text, no fog, no mist, no rain, no glow, no pink, '
    'no purple, no black areas, clear readable details, dark outlines'
)

# one palette a kit, said in words; neighbouring zones differ clearly
KITS = {
    'road': {
        'light': L_ROAD,
        'pal': 'grey stone, wet grey-blue rock, rust-orange lichen and grey-green moss, the deepest shade a deep teal and not black',
        'place': 'an old mountain road held up by a stone retaining wall',
        'ground': 'old mortared stone wall',
        'rim': 'a thick bumpy rim of rounded wet grey-blue mountain rock lumps with grey-green moss in their joints',
        'fill': 'small square grey stone blocks of one size in level courses with fine teal joints and a few small rust-orange lichen spots',
        'one_size': 'the stone blocks and the rock lumps',
        'lip': 'an old cracked stone-paved road edge with a low mossy kerb hanging a few pixels down its front, with small puddles, wet fallen leaves, short tufts of grey-green grass and tiny ferns on it',
        'fringe': 'rock teeth and short broken stone drips of different lengths, hanging fern fronds, thin tree roots and beards of grey-green moss, wet with small water drops on the tips',
    },
    'heath': {
        'light': L_HEATH,
        'pal': 'grey-blue bedrock, teal-green moss, olive tussock and rust-orange lichen, the deepest shade a deep teal and not black',
        'place': 'a wet mountain heath on bare bedrock',
        'ground': 'wet weathered hill bedrock',
        'rim': 'a thick soft bumpy rim of rounded wet bedrock lumps with cushions of dark teal moss',
        'fill': 'grey-blue bedrock in small rounded level layers of one size with teal cracks and small pale grey lichen spots',
        'one_size': 'the rock layers and the lumps',
        'lip': 'a thick mat of wet tussock grass, low heath scrub and moss hanging a few pixels down its front, with small puddles, pebbles and wet leaves on it',
        'fringe': 'rock teeth of different lengths, hanging roots, trailing grass, beards of grey-green moss and two small pitcher plants on thin stems, wet with small water drops on the tips',
    },
    'terrace': {
        'light': L_HOTEL,
        'pal': 'pale grey-green plaster, red-brown brick, slate-teal tile and rust-orange lichen, the deepest shade a deep teal and not black',
        'place': 'the terrace wall of an old abandoned grand hotel',
        'ground': 'old hotel wall',
        'rim': 'a thick smooth rim of moulded pale grey-green plaster with rounded edges, cracked in a few places',
        'fill': 'small red-brown bricks of one size in level courses with a few small patches of pale grey-green plaster and thin dark rain streaks',
        'one_size': 'the bricks and the mouldings',
        'lip': 'a terrace floor edge of small square slate-teal and pale grey chequer tiles over a moulded pale stone cornice hanging a few pixels down its front, with shallow puddles, wet leaves and small weeds on it',
        'fringe': 'broken plaster and brick teeth of different lengths, two rusted iron beam ends, a trailing creeper and beards of moss, wet with small water drops on the tips',
    },
    'cellar': {
        'light': L_CELLAR,
        'pal': 'red-brown brick, grey flagstone, pale grey mortar and dark teal moss, the deepest shade a deep slate-teal and not black',
        'place': 'the cellars under an old grand hotel',
        'ground': 'old cellar brickwork',
        'rim': 'a thick chunky rim of big worn grey flagstones with rounded edges and damp stains',
        'fill': 'red-brown and grey bricks of one size in level courses with pale grey mortar and dark teal moss in a few joints',
        'one_size': 'the bricks and the flagstones',
        'lip': 'a floor edge of big worn grey flagstones with a rounded front hanging a few pixels down, with shallow puddles, a thin trickle of water and crumbs of fallen plaster on it',
        'fringe': 'broken brick teeth of different lengths, two rusty pipe ends, thin pale roots, a strand of old cable and beards of moss, wet with small water drops on the tips',
    },
    'roof': {
        'light': L_ROOF,
        'pal': 'pale grey-green plaster, red-brown brick and roof tile, slate grey and pale silver on the left edges, the deepest shade a deep blue-teal and not black',
        'place': 'the roof terrace of an old abandoned grand hotel',
        'ground': 'old hotel wall under its roof',
        'rim': 'a thick smooth rim of a deep moulded pale stone cornice with rounded edges',
        'fill': 'small red-brown bricks of one size in level courses with a few small patches of pale grey-green plaster',
        'one_size': 'the bricks and the cornice stones',
        'lip': 'a roof terrace floor edge of square red-brown and slate-grey roof tiles over a deep moulded pale stone cornice hanging a few pixels down its front, with shallow puddles, moss cushions and a few fallen slates on it',
        'fringe': 'broken plaster and brick teeth of different lengths, a rusted gutter end, a trailing creeper and beards of moss, wet with small water drops on the tips',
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
                'name': f'bk-tile-{kit}-blocks{twin}',
                'seed': FIRST_SEED + len(out),
                'ratio': R16,
                'magenta': True,
                'text': block_sheet(kit),
            })

    return out


if __name__ == '__main__':
    (HERE / 'batch2.json').write_text(json.dumps(jobs(), indent=2, ensure_ascii=False) + '\n')
