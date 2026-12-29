"""The riverbank's own: the great rain tree, bamboo, sugar palms, the fisher folk's hut and stalls,
the beached boat, the raiders' toll bar, and what lies on the clay."""
import numpy as np
from PIL import Image

from pb_dress_day_tools import bit, canvas, keep, lay, play, sheared, small, stand, stills, swayed, trim


def erased(picture, *boxes):
    pixels = np.asarray(picture).copy()
    for left, top, right, bottom in boxes:
        pixels[top:bottom, left:right] = 0

    return Image.fromarray(pixels)


def rain_tree():
    # the painting's tree has a ladder-fronted tree house: all of it goes, the trunk and roots stay
    bare = erased(bit('river-mid', 4), (25, 100, 80, 150), (34, 150, 70, 168), (60, 142, 78, 167), (27, 96, 40, 101))

    return trim(bare)


def trees():
    keep('rain-tree-small', small(rain_tree(), factor=0.55), 'river', behind=True, sink=1)
    bamboo = bit('river-mid', 1)
    keep('bamboo-grove', small(bamboo, factor=0.78), 'river', behind=True, sink=1)
    keep('bamboo-leaning', sheared(small(bamboo, factor=0.62), 0.14), 'river', behind=True, sink=1)
    keep('bamboo-clump', small(bamboo, factor=0.42), 'river', behind=True, sink=1)
    keep('palm-stand', small(bit('river-mid', 0), factor=0.74), 'river', behind=True, sink=1)
    keep('sugar-palms', bit('river-near', 1), 'river', behind=True, sink=1)
    keep('sugar-palm', lone_palm(), 'river', behind=True, sink=1)


def lone_palm():
    """The left palm alone: its crown is what lies in a round about it, the rest its trunk."""
    pixels = np.asarray(bit('river-near', 1)).copy()
    yy, xx = np.mgrid[:pixels.shape[0], :pixels.shape[1]]
    crown = ((xx - 20) / 21.0) ** 2 + ((yy - 34) / 25.0) ** 2 < 1
    trunk = (xx >= 12) & (xx < 32) & (yy >= 56)
    pixels[~(crown | trunk)] = 0

    return trim(Image.fromarray(pixels))


def houses():
    hut = erased(bit('river-mid', 2), (35, 92, 55, 115))
    keep('stilt-house', small(hut, factor=0.8), 'river', behind=True, sink=1)
    keep('straw-stack', small(bit('river-mid', 3), factor=0.52), 'river', behind=True, sink=1)
    keep('fish-stall', bit('river-near', 0), 'river', behind=True, sink=1)
    keep('spirit-house', bit('river-near', 4), 'river', behind=True, sink=1)
    keep('fish-rack', bit('river-near', 3), 'river', sink=1)
    keep('bamboo-cart', bit('river-near', 2), 'river', sink=2)
    keep('boat-on-logs', bit('river-near', 5), 'river', sink=2)


def post(height, source=None):
    """A bamboo pole `height` tall, cut from the gate's own left post, node after node."""
    pole = bit('bridge-heads', 0).crop((51, 24, 60, 87))
    out = canvas(pole.width, height)
    for top in range(0, height, 27):
        lay(out, pole.crop((0, 3, 9, 30)), 0, top)

    return out


def toll_bar():
    """The raiders' bar in four poses, down to up: two bamboo posts, the pole and its stone."""
    stone = bit('bridge-heads', 0).crop((126, 82, 144, 104))
    frames = []
    for angle in (0, 24, 50, 74):
        out = canvas(108, 128)
        stand(out, post(40), 24)
        stand(out, post(26), 88)
        arm = canvas(128, 128)
        for x in range(52, 126, 18):
            lay(arm, post(20).transpose(Image.Transpose.ROTATE_270).crop((0, 0, 20, 9)), x, 60)
        lay(arm, trim(stone), 38, 55)
        turned = arm.rotate(angle, resample=Image.Resampling.NEAREST, center=(64, 64))
        lay(out, turned, 28 - 64, 97 - 64)
        lay(out, post(12), 24, 91)
        frames.append(out)

    stills('toll-bar', frames, 'river', sink=1)
    keep('toll-gate', small(bit('bridge-heads', 0).crop((32, 0, 119, 89)), factor=0.74), 'river',
         behind=True, sink=1)


def bank_things():
    names = {0: 'shells', 1: 'gourd-bottle', 2: 'river-turtle', 4: 'sticks', 5: 'clay-pot',
             6: 'gourds', 7: 'straw-bundle', 9: 'tethering-post'}
    scales = {0: 0.62, 1: 0.6, 2: 0.6, 4: 0.7, 5: 0.66, 6: 0.55, 7: 0.66, 9: 0.62}
    for index, name in names.items():
        keep(name, small(bit('tile-bank-dress', index), factor=scales[index]), 'river', sink=1)
    keep('bank-basket', small(bit('tile-bank-dress', 3), factor=0.6), 'river', sink=1)
    keep('termite-mound', small(bit('tile-bank-dress', 8), factor=1.0), 'river', sink=2)
    keep('termite-mound-small', small(bit('tile-bank-dress', 8), factor=0.6), 'river', sink=1)


def waving(name, picture, group, shifts=(0, 1, 0, -1), period=24, **options):
    play(name, [swayed(picture, shift) for shift in shifts], group, period, **options)


def plants():
    clumps = bit('river-front', 0)
    cattails, plumes = clumps.crop((0, 0, 37, 66)), clumps.crop((37, 0, 71, 66))
    waving('cattails', small(cattails, factor=0.7), 'river', sink=2)
    waving('cattails-tall', trim(cattails), 'river', sink=2)
    waving('white-reeds', small(plumes, factor=0.75), 'river', sink=2)
    waving('bank-grass', small(bit('tile-bank-dress', 10), factor=0.85), 'river', period=30, sink=2)
    waving('bank-grass-low', small(bit('tile-bank-dress', 10), factor=0.55), 'river', period=30, sink=1)
    waving('sedge', small(bit('tile-bank-dress', 11), factor=0.8), 'river', period=34, sink=1)
    lotus = bit('river-front', 2)
    keep('river-lotus', small(lotus, factor=0.72), 'river', sink=4)
    keep('lotus-leaves', small(lotus.crop((0, 16, 52, 58)), factor=0.6), 'river', sink=4)
    keep('mooring-pole', small(bit('river-front', 3), factor=0.8), 'river', sink=2)
    canoe = erased(bit('river-front', 1), (0, 0, 22, 9))
    keep('dugout', trim(canoe), 'river', sink=3)


def build():
    trees()
    houses()
    toll_bar()
    bank_things()
    plants()
