"""Second wording for the fringes that came back wrong on both seeds of `fringe_batch.py`.

Where the words name stone teeth, the painter made a wall course with a flat bottom; where the kit
is grassy, another strip of grass. Roots, stalactites and hanging things came back right, so the
second wording asks for a few stubs far apart with those dangling between them, or for the roots
alone with no sod. A scene behind the strip (Neak Pean's pool, Ta Prohm's tree) is banned outright.

Most second wordings failed too, so the kits still without a fringe start from one that hangs, of a
kit of the same mission (`STARTS`): painted over at two strengths, it keeps the hanging shape and
takes the kit's own stone and colours. The start paintings are uploaded to the ComfyUI first.
"""
STONE = 'stone'
SOD = 'sod'
RETRY = {
    'ta-prohm': {'tree': STONE},
    'koh-ker': {'moat': STONE, 'top': STONE},
    'phnom-da': {'fields': SOD, 'terrace': STONE},
    'sambor-prei-kuk': {'forest': SOD},
    'preah-khan-kampong-svay': {'gallery': STONE},
    'beng-mealea': {'rubble': SOD, 'pass': STONE},
    'banteay-srei': {'way': STONE},
    'neak-pean': {'edge': SOD, 'pool': STONE, 'drain': STONE},
    'phnom-banan': {'bank': SOD},
    'banteay-chhmar': {'cause': STONE},
}
NO_SCENE = 'no background, no trees, no sky'
STARTS = {
    'ta-prohm': {'tree': ('tp-tile-yard-fringe-b',)},
    'koh-ker': {'moat': ('kk-tile-tier-fringe',), 'top': ('kk-tile-tier-fringe',)},
    'phnom-da': {'fields': ('pd-tile-foot-fringe',)},
    'preah-khan-kampong-svay': {'gallery': ('pk-tile-wall-fringe-b', 'pk-tile-road-fringe-b')},
    'beng-mealea': {'rubble': ('bm-tile-cause-fringe', 'bm-tile-roof-fringe-b'), 'pass': ('bm-tile-roof-fringe',)},
    'banteay-srei': {'way': ('bs-tile-court-fringe',)},
    'neak-pean': {
        'edge': ('np-tile-cause-fringe',), 'pool': ('np-tile-cause-fringe',), 'drain': ('np-tile-cause-fringe',),
    },
    'phnom-banan': {'bank': ('pb-tile-stair-fringe',)},
    'banteay-chhmar': {'cause': ('bc-tile-heap-fringe',)},
}
# 0.6 keeps the start's teeth and roots, 0.75 lets the kit's own stone come through more; a kit whose
# first start gave nothing that hangs tries a second, as seeds -g and -h
STRENGTHS = ((('-e', 0.6), ('-f', 0.75)), (('-g', 0.6), ('-h', 0.75)))


# some missions' fringe words open with "what hangs under <it>, " or "...: ": the second wording
# says that itself
def bare(hang):
    if not hang.startswith('what hangs under'):
        return hang

    for mark in (': ', ', '):
        if mark in hang:
            return hang.split(mark, 1)[1]

    return hang


def retry_words(fringe, kind):
    ground, hang = fringe['ground'], bare(fringe['hang'])
    if kind == STONE:
        what = (
            f'what hangs under the broken underside of {ground}: only a few short broken stubs of it far apart, '
            f'with {hang} dangling down between them, most of each strip open magenta below its band, no wall '
            f'and no course of blocks, {NO_SCENE}'
        )
    else:
        what = (
            f'what hangs under {ground}: only roots, {hang}, dangling down from a thin dark band of earth, no '
            f'grass at all, no blades and no plants on the band, {NO_SCENE}'
        )

    return dict(fringe, hang=what)
