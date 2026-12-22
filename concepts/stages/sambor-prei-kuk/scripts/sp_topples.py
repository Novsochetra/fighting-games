"""Everything the hero fells in Sambor Prei Kuk, from the cleaned paintings to the game's own files:

    assets/backdrops/sambor-prei-kuk/topples/<look>.png   frames side by side: standing, leaning, two
                                                          giving way, then one for each angle of its fall
    assets/backdrops/sambor-prei-kuk/topples/sp-shore.png   a timber shore: standing, going over, down
    assets/backdrops/sambor-prei-kuk/topples/sp-terrace-rubble.png, -left.png
    assets/backdrops/sambor-prei-kuk/decks/sp-<thing>-bridge.png   the fallen thing as a deck
    assets/sprites/fx/toppleDust.png, toppleRoll.png, toppleDoves.png

It prints the numbers for src/data/backdrops/sambor-prei-kuk-topples.js and src/data/topple-fx-sprites.js.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_topples.py [tree shell tower pier terracePier shore fx]
"""
import sys

import numpy as np
from PIL import Image

import sp_topples_shells as shells
import sp_zone_fig_pier as fig_pier
import sp_zone_moat_shell as moat_shell
import sp_zone_ravine_tower as ravine_tower
import sp_zone_terrace_pier as terrace_pier
import sp_zone_terrace_pier_right as right_pier
import sp_zone_terrace_rubble as heaps
from sp_topples_bits import shore_strip
from sp_topples_cut import FX, OUT
from sp_topples_decks import tree_deck
from sp_topples_doves import dove_frames
from sp_topples_dust import ROLL, WALL, dust_frames
from sp_topples_fall import Fall, frames, strip
from sp_topples_shape import folded, values
from sp_topples_tree import chopped, lying_tree, standing_tree
from sp_zone_fig_fx import gilded


def saved(image, path, colours):
    """an indexed picture: its few colours and one clear entry"""
    path.parent.mkdir(parents=True, exist_ok=True)
    array = values(image)
    solid = array[..., 3] > 0
    tones, indexes = np.unique(array[solid][:, :3], axis=0, return_inverse=True)
    assert len(tones) <= colours, (path.name, len(tones))

    flat = np.zeros(array.shape[:2], np.uint8)
    flat[solid] = indexes.reshape(-1) + 1
    out = Image.fromarray(flat, 'P')
    out.putpalette([0, 0, 0] + [int(value) for value in tones.reshape(-1)])
    out.save(path, transparency=0, optimize=True)
    print(f'{path.name}: {out.size[0]} x {out.size[1]}, {len(tones)} colours')


def tree():
    # it leans well out over the gully, an axe cut in its foot, short enough that its broken crown shows
    fall = Fall(
        chopped(standing_tree(136)), [chopped(standing_tree(143)), chopped(standing_tree(150))], (46, 154), (212, 190), 17,
        back=8, set_in=3, upright=(11, 13, 10, 16), angles=(20, 26, 32, 39, 47, 56, 66, 77, 87),
    )
    deck, walk = tree_deck(lying_tree(), 144, 20, 12)
    fallen, deck = folded([strip(frames(fall)), deck], 32)
    saved(fallen, OUT / 'topples/sp-tree.png', 32)
    saved(deck, OUT / 'decks/sp-tree-bridge.png', 32)
    print(f'  frame: {fall.size}, foot: {fall.foot}, lean: {fall.upright[1]}, fall: {fall.angles}, walk: {walk}')


def bare(look, wall, length, floor=None, **placed):
    """a wall drawn brick by brick (sp_mason), the same one standing, falling and as its bridge"""
    placed = {'size': (214, 198), 'foot': (54, 152), 'back': 5, **placed}
    angles = Fall.upright + Fall.angles
    bridge, walk = shells.deck(wall, length, placed['back'], floor)
    fallen, bridge = shells.fewer([strip(shells.frames(wall, angles, **placed)), bridge], 32)
    saved(fallen, OUT / f'topples/sp-{look}.png', 32)
    saved(bridge, OUT / f'decks/sp-{look}-bridge.png', 32)
    print(f"  frame: {placed['size']}, foot: {placed['foot']}, lean: {angles[1]}, fall: {angles[4:]}, walk: {walk}")


def shell():
    bare('shell', moat_shell, 144)


def tower():
    # the ravine's bed lies 48 under its lip
    bare('tower', ravine_tower, 128, floor=48, size=(220, 198), foot=(60, 152))


def pier():
    bare('pier', fig_pier, 128, size=(238, 212), foot=(56, 166), back=9)


def terrace():
    # two piers of their own shapes: the right one falls left, its strip drawn to be turned round
    angles, size, foot = (6, 10, 8, 13, 16, 23, 31, 40, 50, 61, 73, 86), (112, 96), (34, 84)
    right = shells.frames(terrace_pier, angles, size, foot, back=1, bridge=False)
    left = shells.turned_round(right_pier.STANDING, angles, size, foot)
    # half way down the sun is on its upper side again, whichever way it falls
    felled = shells.frames(right_pier.FELLED, angles, size, foot, back=1, bridge=False)
    pictures = shells.fewer([
        strip(right), strip(left[:7] + felled[7:]),
        heaps.rubble(terrace_pier, heaps.LEFT, 3), heaps.rubble(right_pier.FELLED, heaps.RIGHT, 5, right_pier.STANDING),
    ], 32)
    for name, one in zip(('terrace-pier', 'terrace-pier-left', 'terrace-rubble', 'terrace-rubble-left'), pictures):
        saved(one, OUT / f'topples/sp-{name}.png', 32)


def shore():
    pictures = folded(shore_strip(), 16)
    saved(strip(pictures), OUT / 'topples/sp-shore.png', 16)


def fx():
    for name, cloud in (('toppleDust', WALL), ('toppleRoll', ROLL)):
        dust = gilded(dust_frames(cloud))
        saved(strip(dust), FX / f'{name}.png', 16)
        print(f'  frame {cloud.size}, foot {cloud.foot}, {len(dust)} frames')

    doves = dove_frames()
    saved(strip(doves), FX / 'toppleDoves.png', 16)
    print(f'  frame {doves[0].size}, foot (76, 96), {len(doves)} frames')


MAKERS = {'tree': tree, 'shell': shell, 'tower': tower, 'pier': pier, 'terracePier': terrace, 'shore': shore, 'fx': fx}

if __name__ == '__main__':
    for name in sys.argv[1:] or MAKERS:
        MAKERS[name]()
