"""The fringe of every tile kit as a painting of its own: what hangs under a kit's undersides.

A block sheet asks for its fringe among five other pieces, and the painter turns it into a second
strip to walk on (grass, a stone course) nearly every time. Alone, with nothing else to paint, it
hangs. The cutter folds the strip onto the block sheet's palette, so it still matches the kit.

    python3 fringe_batch.py <mission>   writes <mission>/scripts/batch-fringe.json

Queue it with the mission's own `./gen.py batch-fringe.json`. Kits whose fringe came back wrong on both
seeds get two more, `-c` and `-d`, in a second wording, and those still without one `-e` and `-f`
(then `-g` and `-h`), started from another kit's fringe that hangs (`fringe_retry.py`).
"""
import importlib
import json
import sys
from pathlib import Path

from fringe_retry import RETRY, STARTS, STRENGTHS, retry_words

HERE = Path(__file__).resolve().parent
WIDESCREEN = '16:9 (Widescreen)'
# each mission's fringes take seeds past everything its other batches use
MISSIONS = {
    'ta-prohm': ('tp', 15015, 'tp_blocks_batch'),
    'preah-vihear': ('pv', 16009, 'pv_blocks_batch'),
    'koh-ker': ('kk', 17009, 'kk_blocks_batch'),
    'phnom-da': ('pd', 20901, 'batch_parts.common'),
    'sambor-prei-kuk': ('sp', 21901, 'batch_parts.common'),
    'preah-khan-kampong-svay': ('pk', 22901, 'batch_parts.common'),
    'beng-mealea': ('bm', 23901, 'batch_parts.common'),
    'banteay-srei': ('bs', 24901, 'batch_parts.common'),
    'neak-pean': ('np', 25901, 'batch_parts.common'),
    'phnom-banan': ('pb', 26901, 'batch_parts.common'),
    'banteay-chhmar': ('bc', 27901, 'batch_parts.common'),
}
# "tileset" or "sheet" would bring grid lines and labels, as on the block sheets
OPENING = (
    'pixel art terrain pieces for a side-scrolling platform game, one single painting, straight side view at eye '
    'level, flat with no perspective'
)
END = (
    'no ladders, no flags, no signs, no symbols, no people, no text, no fog, no mist, no rain, no glow, no pink, '
    'no purple, no black areas, clear readable details, dark outlines'
)


# every mission's words are a package named batch_parts: a cached one would answer for the next mission
def mission_words(mission):
    name = MISSIONS[mission][2]
    for cached in [cached for cached in sys.modules if cached.split('.')[0] in ('batch_parts', name)]:
        del sys.modules[cached]

    folder = str(HERE / mission / 'scripts')
    sys.path.insert(0, folder)
    try:
        module = importlib.import_module(name)
    finally:
        sys.path.remove(folder)

    return getattr(module, 'KITS', None) or module.ZONES, module


# mat first: where a kit has both words, it says the most about the stone the strip hangs from
def band_of(words, hang):
    named = words.get('mat') or words.get('ground') or words.get('border')
    if named:
        return named

    if hang.startswith('what hangs under ') and ':' in hang:
        return hang[len('what hangs under '):hang.index(':')]

    return 'the floor it hangs under'


def fringe_words(kit, words, module):
    hang = words.get('fringe') or words.get('hang') or ''
    palette = words.get('pal') or words.get('palette') or getattr(module, 'PALETTE', {}).get(kit, '')
    ground = band_of(words, hang)

    return {
        'hang': hang, 'palette': palette, 'ground': ground, 'light': words['light'],
        'green': getattr(module, 'GREEN', ''),
    }


def fringe_sheet(words):
    # some missions' words already open with "what hangs under ..."
    what = words['hang']
    if not what.startswith('what hangs'):
        what = f'what hangs under {words["ground"]}: {what}'

    green = f'{words["green"]}, ' if words['green'] else ''

    return (
        f'{OPENING}, two long straight level strips set well apart one above the other with a wide gap of flat '
        f'magenta between them, each strip is {what}; each strip has a flat straight level top edge, a thin band of '
        f'{words["ground"]} cut clean as if sawn, and everything on it hangs down from that edge toward the bottom '
        f'of the picture in pieces of different lengths with flat magenta between them, so the bottom edge is '
        f'ragged and open; nothing grows up from the top edge, no grass and no ground on top, all of it in one '
        f'palette of {words["palette"]}, lit by {words["light"]}, {green}nothing touching the edges of the picture, '
        f'{END}'
    )


def job(name, seed, text):
    return {'name': name, 'seed': seed, 'ratio': WIDESCREEN, 'magenta': True, 'text': text}


def started_jobs(name, seed, start, strengths, text):
    return [dict(job(f'{name}{twin}', seed + i, text), init=f'{start}_00001_.png', denoise=strength)
            for i, (twin, strength) in enumerate(strengths)]


def jobs(mission):
    prefix, first_seed, _ = MISSIONS[mission]
    kits, module = mission_words(mission)

    made = []
    for kit, words in kits.items():
        fringe = fringe_words(kit, words, module)
        if not fringe['hang']:
            continue

        made += [job(f'{prefix}-tile-{kit}-fringe{twin}', first_seed + len(made) + i, fringe_sheet(fringe))
                 for i, twin in enumerate(('', '-b'))]

    # the second wording's seeds follow every first one, so no seed already painted moves
    for kit, kind in RETRY.get(mission, {}).items():
        fringe = retry_words(fringe_words(kit, kits[kit], module), kind)
        made += [job(f'{prefix}-tile-{kit}-fringe{twin}', first_seed + len(made) + i, fringe_sheet(fringe))
                 for i, twin in enumerate(('-c', '-d'))]

    # every kit's first start comes before any second one, so a second start moves no seed
    for attempt, strengths in enumerate(STRENGTHS):
        for kit, starts in STARTS.get(mission, {}).items():
            if attempt < len(starts):
                made += started_jobs(f'{prefix}-tile-{kit}-fringe', first_seed + len(made), starts[attempt],
                                     strengths, fringe_sheet(fringe_words(kit, kits[kit], module)))

    return made


if __name__ == '__main__':
    name = sys.argv[1]
    batch = HERE / name / 'scripts/batch-fringe.json'

    made = jobs(name)

    batch.write_text(json.dumps(made, indent=2, ensure_ascii=False) + '\n')
    print(batch, len(made))
