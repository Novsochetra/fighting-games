"""Preah Vihear's four ground kits (`pv-foot`, `pv-stairs`, `pv-cause`, `pv-edge`), each as one
painting of a rounded block cut 3 x 3.

The kits in the game were cut from batch 2's many separate paintings, which Krea painted in
different hues and stone sizes (scripts/tiles.py): the causeway's red laterite sits beside blue
stone, the stairs' warm tops on grey-blue courses. A block sheet is one painting, so every cell cut
from it shares one palette, one light and one stone size, as Koh Ker's block sheets do
(concepts/stages/koh-ker/scripts/kk_blocks_batch.py, whose words these follow). Writes
batch-blocks.json beside it: `python3 pv_blocks_batch.py`.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
WIDESCREEN = '16:9 (Widescreen)'
# mission 16's block sheets take their own range, as Koh Ker's took 17001 and on
FIRST_SEED = 16001

# a block sheet is not called a tileset or a sheet: those words bring grid lines and labels
SHEET_OPENING = (
    'pixel art terrain pieces for a side-scrolling platform game, one single painting, straight side view at eye '
    'level, flat with no perspective, only the front faces are visible and the top surfaces are not visible'
)
SHEET_END = (
    'no ladders, no flags, no signs, no symbols, no people, no text, no fog, no mist, no rain, no glow, no pink, '
    'no purple, no black areas, clear readable details, dark outlines'
)
# the hero's green is his alone here (ramps.py): what grows is dry
GREEN = 'dry olive and straw gold and no green'

# the mission climbs toward a sun on the right that sinks redder zone by zone: light from the right
L_FOOT = 'warm amber late afternoon sunlight from the upper right with cool slate-blue shadows on the left sides and undersides'
L_STAIRS = 'golden hour sunlight from the upper right with cool slate-blue shadows on the left sides and undersides'
L_CAUSE = 'low golden sunlight from the right with a warm orange rim on the right edges and cool slate-blue shadows on the left sides and undersides'
L_EDGE = 'red sunset light from the right with a hot orange rim on the right edges and deep slate-blue shadows on the left sides and undersides, mid-bright and not dark'

# one palette a kit, the build spec's ramps (ramps.py) said in words
KITS = {
    'foot': {
        'light': L_FOOT,
        'pal': 'rust-red laterite, warm sandstone tan, dry straw gold and dry olive, the deepest shade a deep slate-blue and not black',
        'place': 'a forest path at the foot of a sandstone cliff',
        'ground': 'packed laterite earth',
        'rim': 'a thick bumpy rim of rounded red-brown laterite boulders',
        'fill': 'packed rust-red earth with small rounded laterite stones of one size scattered evenly',
        'one_size': 'the boulders and the stones',
        'lip': 'a dry forest path of packed earth with dry straw grass and fallen dry leaves hanging a few pixels down its front',
        'fringe': 'dry roots of different lengths, small clods of earth and pebbles',
    },
    'stairs': {
        'light': L_STAIRS,
        'pal': 'warm sandstone tan and gold, grey-blue sandstone, slate blue and dry straw, the deepest shade a deep slate-blue and not black',
        'place': 'the terraces of a stairway of ancient Khmer temple gates on a mountain ridge',
        'ground': 'sandstone masonry',
        'rim': 'a thick smooth rim of big worn warm sandstone blocks with rounded edges',
        'fill': 'square grey-blue sandstone blocks of one size in level courses with fine slate joints',
        'one_size': 'the sandstone blocks',
        'lip': 'big worn warm sandstone paving slabs with drifted sand, dry tufts and a few fallen frangipani flowers, hanging a few pixels down its front',
        'fringe': 'broken stone teeth of different lengths, dry roots and a dry creeper',
    },
    'cause': {
        'light': L_CAUSE,
        'pal': 'red-brown laterite, grey-blue sandstone, warm orange on the right edges and dry straw, the deepest shade a deep slate-blue and not black',
        'place': 'a long raised temple causeway on a windy mountain ridge',
        'ground': 'laterite masonry',
        'rim': 'a thick smooth rim of worn grey-blue sandstone kerb blocks with rounded edges',
        'fill': 'square red-brown laterite blocks of one size in level courses with fine slate joints, pitted with small holes',
        'one_size': 'the laterite blocks and the kerb stones',
        'lip': 'a grey-blue sandstone kerb with a moulded front hanging a few pixels down, dry wind-bent grass and drifted sand on it',
        'fringe': 'broken laterite teeth of different lengths and dry roots',
    },
    'edge': {
        'light': L_EDGE,
        'pal': 'dark slate-blue rock, cool grey, hot orange and sunset red on the right edges and dark dry grass, the deepest shade a deep navy slate and not black',
        'place': 'the bare rock edge of a mountain cliff at sunset',
        'ground': 'layered cliff rock',
        'rim': 'a thick bumpy rim of rounded dark slate rock lumps',
        'fill': 'dark slate-blue rock in small level strata of one size with fine cracks',
        'one_size': 'the rock lumps and the strata',
        'lip': 'a bare rock ledge with dark wind-bent grass tufts and a few loose stones hanging a few pixels down its front',
        'fringe': 'jagged rock teeth of different lengths and dark roots',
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
                'name': f'pv-tile-{kit}-blocks{twin}',
                'seed': FIRST_SEED + len(out),
                'ratio': WIDESCREEN,
                'magenta': True,
                'text': block_sheet(kit),
            })

    return out


if __name__ == '__main__':
    (HERE / 'batch-blocks.json').write_text(json.dumps(jobs(), indent=2, ensure_ascii=False) + '\n')
