"""Writes the three tables of dressing: how each piece plays, how deep it sits, where its flames are
and which stand behind the fight.
"""
# ticks a frame, for every piece that moves
PERIODS = {
    18: 'br-prow',
    24: 'br-silk br-silk-long',
    8: 'br-kitchen br-lamp-stand br-brazier br-candle-stand br-lamp-bowls br-candle-block br-lamp-row '
       'br-lamp-hung cw-lamp-hung br-cook-fire br-arch-niche br-shrine br-candles mt-drip',
    12: 'br-incense br-butterfly',
    40: 'br-man-drum br-woman-hearth br-man-gong br-oxen br-oxen-ford br-dove',
    55: 'br-girl-points br-boy-bowl br-grandmother br-crab mt-kingfisher mt-turtle',
    30: 'br-hen br-hen-white br-hen-mother br-frog mt-duck mt-heron br-creeper cw-creeper '
        'br-swallow-nest mt-lotus mt-lotus-few mt-lotus-tall',
    20: 'br-chicks br-tuft br-tuft-low br-tuft-green cw-tuft cw-sedge br-marigolds br-marigolds-low '
        'br-swallows',
    16: 'cw-crane',
    6: 'br-spout mt-dragonfly',
    10: 'mt-egret',
}
WIND = 'br-tuft br-tuft-low br-tuft-green cw-tuft cw-sedge br-marigolds br-marigolds-low'.split()
# the carved stone, the offerings and the villagers only watch
BEHIND = ('br-man-drum br-woman-hearth br-man-gong br-girl-points br-boy-bowl br-grandmother mt-gate '
          'cw-serpent-head cw-serpent-head-east cw-serpent-rail br-arch-culvert br-arch-road '
          'br-arch-niche br-prow cw-lion br-spirit-house br-shrine br-cairn br-incense-jar br-lotus-bowl').split()
# rows into the floor: roots and clay a little; what floats or wades, down to the line it is set on
SINK = {'br-tree': 2, 'cw-tree': 2, 'br-cracks': 2, 'br-cracks-wide': 2, 'br-cracks-small': 2,
        'br-tuft': 1, 'br-tuft-low': 1, 'br-tuft-green': 1, 'cw-tuft': 1, 'cw-sedge': 1,
        'br-pebbles': 1, 'br-pebbles-few': 1, 'cw-pebbles': 1, 'br-leaves': 1, 'mt-block': 4,
        'mt-block-low': 4, 'mt-block-tall': 4, 'mt-duck': 2, 'mt-lotus': 21, 'mt-lotus-few': 19,
        'mt-lotus-tall': 23, 'mt-pads': 5, 'mt-lily': 9, 'cw-reeds': 2, 'mt-heron': 4}
# flames, as shares of the piece's width and rows from its top
LIT = {
    'br-kitchen': ((0.43, -12),), 'br-cook-fire': ((0.5, -6),), 'br-lamp-stand': ((0.5, 10),),
    'br-brazier': ((0.5, 11),), 'br-candle-stand': ((0.5, 6),), 'br-lamp-bowls': ((0.15, 3), (0.85, 3)),
    'br-candle-block': ((0.5, 4),), 'br-lamp-row': ((0.25, 4), (0.75, 4)), 'br-lamp-hung': ((0.5, 29),),
    'cw-lamp-hung': ((0.5, 43),), 'br-arch-niche': ((0.46, -16),), 'br-shrine': ((0.5, -31),),
    'br-candles': ((0.5, 5),),
}
HEADS = {
    'baray': ('BARAY_PIECES', "the dike village, the dry bed and what is small and alive on it; "
                              '`myna-0..2` and `myna-flight-0..7` are the tell'),
    'causeway': ('CAUSEWAY_PIECES', "the causeway's carved ends, the raiders' loading place and the green shore"),
    'moat': ('MOAT_PIECES', 'what stands in, floats on and flies over the moat; on the water itself they '
                            'are set by the zone\'s `flood.floats`, not as dressing'),
}
IMPORTS = "import { playing, still } from './banteay-chhmar-dress-make.js';\n"


def zone_of(name):
    if name.startswith('mt-'):
        return 'moat'

    return 'causeway' if name.startswith('cw-') or name in ('hide-tarp', 'hide-sledge') else 'baray'


def spot(picture, share, row):
    """A row counted from the foot when it is negative."""
    return [round(picture.width * share), row if row >= 0 else picture.height + row]


def options(name, frames):
    out = []
    if name in SINK:
        out.append(f'sink: {SINK[name]}')

    if name in BEHIND:
        out.append('behind: true')

    if name in WIND:
        out.append('wind: true')

    if name in LIT:
        points = ', '.join(str(spot(frames[0], *point)) for point in LIT[name])
        out.append(f'lit: [{points}]')

    return f"{{ {', '.join(out)} }}" if out else ''


def period_of(name):
    for period, names in PERIODS.items():
        if name in names.split():
            return period

    return 40 if name == 'myna' else 4


def entries(pieces, names):
    """One call for the pieces that share how they play."""
    groups = {}
    for name in names:
        frames = pieces[name]
        key = (len(frames), period_of(name) if len(frames) > 1 else 0, options(name, frames))
        groups.setdefault(key, []).append(name)

    lines = []
    for (count, period, extra), group in sorted(groups.items()):
        listed = ' '.join(group)
        tail = f', {extra}' if extra else ''
        call = f"playing('{listed}', {count}, {period}{tail})" if count > 1 else f"still('{listed}'{tail})"
        lines.append(f'  ...{call},\n')

    return ''.join(lines)


def tables(pieces, folder):
    for zone, (constant, about) in HEADS.items():
        names = [name for name in pieces if zone_of(name) == zone]
        text = (f'{IMPORTS}\n// {about}; made by concepts/stages/banteay-chhmar/scripts/bc_dress_morning.py\n'
                f'export const {constant} = {{\n{entries(pieces, names)}}};\n')
        (folder / f'banteay-chhmar-dress-{zone}.js').write_text(text)
