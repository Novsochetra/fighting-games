"""The knife a raider throws on this road (assets/sprites/fx/npKnife.png, the fighters' density): the eight turns of
`chatgpt/rework/np-knife-turn.png`, each painted by itself on a green ground, so that no pink lies in its steel, cut
plainly by the owner's Pixelize (np_prow_cut.py).

    ~/flux3-env/bin/python concepts/stages/neak-pean/scripts/np_crew_knife.py [--look <picture>]
"""
import sys

from PIL import Image

from np_art import GAME
from np_fit import onto, palette_of
from np_prow_cut import Pose, cut

OUT = GAME / 'sprites/fx/npKnife.png'
CELL = 26
# the painting's pixels to one of the sheet's: some eighteen of them long, about one and a half times the
# blade in the slinger's hand. Each turn has its own, where his outline comes through best
STEPS = (15.8, 15.0, 15.2, 15.4, 15.4, 15.2, 15.0, 15.2)
# with fewer the near white edge of the blade turns grey, and it is lost against the pale lake
COLOURS = 16
# the painting's box round each turn, and the spot halfway between its point and the end of its handle
TURNS = (
    ((40, 200, 346, 304), (193, 252)), ((466, 130, 696, 362), (581, 246)),
    ((908, 94, 1014, 394), (961, 244)), ((1222, 130, 1454, 362), (1338, 246)),
    ((40, 716, 346, 820), (192, 768)), ((466, 644, 696, 874), (581, 759)),
    ((908, 600, 1014, 912), (960, 756)), ((1222, 644, 1454, 874), (1338, 759)),
)


# what the green ground left in the dark of an outline goes to the outline's own colour (`is_ground`)
def main():
    strip = Image.new('RGBA', (CELL * len(TURNS), CELL))
    for turn, (box, middle) in enumerate(TURNS):
        knife, (ahead, down), _ = cut(Pose('np-knife-turn', box, STEPS[turn], middle), f'knife{turn}')
        strip.paste(knife.crop((ahead - CELL // 2, down - CELL // 2, ahead + CELL // 2, down + CELL // 2)), (CELL * turn, 0))

    palette = palette_of([strip], COLOURS).round()
    is_ground = (palette[:, 1] > palette[:, 0] + 8) & (palette.sum(1) < 120)
    strip = onto(strip, palette[~is_ground])
    strip.save(sys.argv[-1] if '--look' in sys.argv else OUT, optimize=True)


if __name__ == '__main__':
    main()
