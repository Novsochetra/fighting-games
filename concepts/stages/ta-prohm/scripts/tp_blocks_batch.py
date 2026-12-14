"""Ta Prohm's four ground kits (`tpYard`, `tpTunnel`, `tpRoof`, `tpTree`), each as one painting of a
rounded block cut 3 x 3.

The kits in the game were cut from many separate paintings that never agreed: the yard's sandstone
tops sit on red laterite fill over grey undersides, and the court's cream tops on green and teal
stone. A block sheet is one painting, so every cell cut from it shares one palette, one light and
one stone size, as Koh Ker's batch 2 does (concepts/stages/koh-ker/scripts/kk_blocks_batch.py, whose
words these follow). Writes batch-blocks.json beside it: `python3 tp_blocks_batch.py`.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
WIDESCREEN = '16:9 (Widescreen)'
# mission 15's block sheets take their own range, as Koh Ker's took 17001 and on
FIRST_SEED = 15001

# a block sheet is not called a tileset or a sheet: those words bring grid lines and labels
SHEET_OPENING = (
    'pixel art terrain pieces for a side-scrolling platform game, one single painting, straight side view at eye '
    'level, flat with no perspective, only the front faces are visible and the top surfaces are not visible'
)
SHEET_END = (
    'no ladders, no flags, no signs, no symbols, no people, no text, no fog, no mist, no rain, no glow, no pink, '
    'no purple, no black areas, clear readable details, dark outlines'
)
GREEN = 'moss green and deep leaf green and no bright emerald green'

# late afternoon, the sun low in the west: light from the upper left (ta-prohm-scenes.js)
L_YARD = 'warm late afternoon sunlight slanting from the upper left with cool grey-green shadows on the right sides and undersides'
L_TUNNEL = 'dim cool daylight falling in from the upper left through holes in the stone with deep green-grey shadows on the right sides and undersides, mid-bright and not dark'
L_ROOF = 'warm late afternoon sunlight from the upper left among the tree crowns with cool grey-green shadows on the right sides and undersides'
L_TREE = 'soft gold afternoon light from the upper left in a forest clearing with cool teal-green shadows on the right sides and undersides'

# one palette a kit, said in words; neighbouring zones differ clearly
KITS = {
    'yard': {
        'light': L_YARD,
        'pal': 'rust-brown laterite, grey-buff sandstone, moss green and pale lichen, the deepest shade a deep green-grey and not black',
        'place': 'the heaved stone yard of an ancient Khmer temple taken back by the forest',
        'ground': 'laterite masonry',
        'rim': 'a thick chunky rim of worn grey-buff sandstone blocks with rounded edges and green moss in their joints',
        'fill': 'square rust-brown laterite blocks of one size in level courses with fine dark joints, pitted with small holes',
        'one_size': 'the laterite blocks and the sandstone blocks',
        'lip': 'heaved grey-buff sandstone paving slabs with moss and grass in the joints and a few fallen leaves, hanging a few pixels down its front',
        'fringe': 'thin pale aerial roots of different lengths, broken laterite teeth, a small fern and beards of moss',
    },
    'tunnel': {
        'light': L_TUNNEL,
        'pal': 'grey-green sandstone, cool slate, pale root tan and dark moss, the deepest shade a deep green-slate and not black',
        'place': 'the stone galleries under an ancient Khmer temple',
        'ground': 'sandstone gallery wall',
        'rim': 'a thick smooth rim of big worn grey-green sandstone blocks with rounded edges',
        'fill': 'grey-green sandstone blocks of one size in level courses with fine dark joints and faint damp stains',
        'one_size': 'the sandstone blocks',
        'lip': 'a worn floor of big grey-green flagstones with a rounded front hanging a few pixels down, grit, a few small fallen stones and a thin root across it',
        'fringe': 'pale tree roots pushing through the joints in tangles of different lengths, broken stone teeth and beards of moss',
    },
    'roof': {
        'light': L_ROOF,
        'pal': 'grey-green sandstone, pale grey lichen, moss green and warm tan, the deepest shade a deep teal-grey and not black',
        'place': 'the stone roof of an ancient Khmer temple gallery among the tree crowns',
        'ground': 'corbelled sandstone roof',
        'rim': 'a thick rim of big worn grey-green sandstone coping blocks with rounded edges and pale lichen',
        'fill': 'rows of rounded grey-green sandstone corbel stones of one size in level courses, with small pale lichen spots',
        'one_size': 'the corbel stones and the coping blocks',
        'lip': 'a worn sandstone ridge coping with moss, small ferns and fallen leaves hanging a few pixels down its front',
        'fringe': 'tree roots of different lengths, broken corbel teeth, a trailing liana and small ferns',
    },
    'tree': {
        'light': L_TREE,
        'pal': 'pale cream sandstone, grey-green stone, pale root tan and moss green, the deepest shade a deep teal-green and not black',
        'place': 'the paved court of the great tree in an ancient Khmer temple',
        'ground': 'sandstone paving on its plinth',
        'rim': 'a thick smooth rim of big pale cream sandstone blocks with rounded edges, crossed by thin pale roots',
        'fill': 'square grey-green sandstone blocks of one size in level courses with fine dark joints',
        'one_size': 'the sandstone blocks',
        'lip': 'big pale cream sandstone paving slabs lifted a little by roots, moss in the joints and a few fallen leaves, hanging a few pixels down its front',
        'fringe': 'thick and thin pale tree roots of different lengths, broken stone teeth and beards of moss',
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
                'name': f'tp-tile-{kit}-blocks{twin}',
                'seed': FIRST_SEED + len(out),
                'ratio': WIDESCREEN,
                'magenta': True,
                'text': block_sheet(kit),
            })

    return out


if __name__ == '__main__':
    (HERE / 'batch-blocks.json').write_text(json.dumps(jobs(), indent=2, ensure_ascii=False) + '\n')
