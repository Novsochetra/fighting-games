"""Things on the water the raft goes by, each a picture of its own with its waterline and its shade on the
water (assets/backdrops/beng-mealea/dress/crossing-*.png, laid by the crossing's dress): lotus in clumps,
reeds, the old stones' decks, and the buffalo with an egret on her back.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_crossing_dress.py                # all
    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_crossing_dress.py lone-80 catch  # some
"""
import sys

from bm_art import onto, palette_of, save, shrunk, snapped, trimmed, without_specks
from bm_scene_crossing_beast import MOODS, buffalo
from bm_scene_crossing_catch import catch_frames
from bm_scene_crossing_egret import egret_frames, egret_left_frames
from bm_scene_crossing_fishers import lift_net_frames, stage
from bm_scene_crossing_hood import naga
from bm_scene_crossing_life import kingfisher_frames, on_water, rower_frames
from bm_scene_crossing_lotus import lotus_island
from bm_scene_crossing_old_road import alone, broken_end, lone
from bm_scene_crossing_parts import clear, recast
from bm_scene_crossing_steps import held_block, roost
from bm_scene_crossing_streamer import streamer_frames
from bm_scene_crossing_sunk import last_head, sunk_block, sunk_length, tipped
from bm_scene_crossing_terrapin import terrapin_frames
from bm_scene_crossing_things import READ, afloat, reeds
from bm_scene_crossing_trap import trap_stage

# the row of a floating picture the water's surface lies on, from its foot (`sink` in the pieces)
UNDER = 12
FRONT = {'grass': (0, 23, 39, 96)}


def trimmed_top(image):
    return image.crop((0, image.getchannel('A').getbbox()[1], image.width, image.height))


def standing(piece, seed, deep=0.4):
    out = clear(piece.width + 10, piece.height + UNDER)
    afloat(out, piece, 5, piece.height - 1, 0.0, seed, deep)

    return out


def front_piece(name, tall, **look):
    cut = recast(snapped('moat-front').crop(FRONT[name]), **{**READ, 'light': 190, **look})
    whole = trimmed(without_specks(cut, 14))

    return shrunk(whole, height=tall) if tall < whole.height else whole


STILL = {
    'decks/crossing-lone-80': lone,
    'decks/crossing-lone-32': broken_end,
    'decks/crossing-column-32': alone,
    'decks/crossing-head-32': last_head,
    'decks/crossing-block-32': sunk_block,
    'decks/crossing-held-32': held_block,
    'decks/crossing-tipped-24': tipped,
    'decks/crossing-sunk-40': sunk_length,
    'decks/crossing-trap-32': trap_stage,
    'decks/crossing-stage-48': stage,
    'dress/crossing-roost': roost,
    'dress/crossing-naga': naga,
}
# what floats, and how far its head goes in the wind
AFLOAT = {
    'lotus-1': (lambda: trimmed_top(lotus_island('lotus-1')), 1.6),
    'lotus-2': (lambda: trimmed_top(lotus_island('lotus-2')), 1.6),
    'lotus-3': (lambda: trimmed_top(lotus_island('lotus-3')), 1.0),
    'reeds-0': (lambda: standing(front_piece('grass', 42, green='leaf'), 4), 3.2),
    'reeds-1': (lambda: standing(reeds(1.0), 6), 2.0),
}


def framed(name, frames, colours=16):
    """Every frame of a thing on one palette, so none of them blinks as it plays."""
    palette = palette_of(frames, colours)
    for i, picture in enumerate(frames):
        save(onto(picture, palette), f'backdrops/beng-mealea/dress/crossing-{name}-{i}.png', colours)

    print(name, len(frames), frames[0].size)


FRAMES = {
    'egret': egret_frames, 'egret-left': egret_left_frames, 'kingfisher': kingfisher_frames, 'rower': rower_frames,
    'streamer': streamer_frames, 'terrapin': terrapin_frames, 'lift-net': lift_net_frames, 'catch': catch_frames,
    'buffalo': lambda: [buffalo(mood) for mood in range(len(MOODS))],
}


if __name__ == '__main__':
    asked = sys.argv[1:]
    wanted = lambda name: not asked or name.split('/')[-1].removeprefix('crossing-') in asked
    for name, make in STILL.items():
        if wanted(name):
            picture = make()
            colours = 24 if name.startswith('decks') else 16
            picture = onto(picture, palette_of([picture], colours))
            print(save(picture, f'backdrops/beng-mealea/{name}.png', colours).stem, picture.size)

    for name, (make, reach) in AFLOAT.items():
        if wanted(name):
            picture = make()
            framed(name, on_water(picture, picture.height - UNDER, reach, len(name)))

    for name, make in FRAMES.items():
        if wanted(name):
            framed(name, make(), 24 if name == 'buffalo' else 16)
