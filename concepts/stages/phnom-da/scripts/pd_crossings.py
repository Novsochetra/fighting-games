"""Cuts and saves the rope bridge and what the boats throw up, and the bare ferry, boats and
landings that `pd_zone_canal_ferry.py` lights, roofs and lashes. Run: ~/flux3-env/bin/python concepts/stages/phnom-da/scripts/pd_crossings.py"""
import sys

import numpy as np

from pd_art import BACKDROPS, GAME, PIECES, sheet
from pd_crossings_boats import broken, ferry, longboat, punt
from pd_crossings_bridge import bridge_sheet, whole
from pd_crossings_posts import far_post, near_post
from pd_crossings_stages import far_stage, near_stage
from pd_crossings_tools import image, indexed, side_by_side
from pd_crossings_water import egret, fish, splash, wake


def pictures():
    raiders, small = longboat(), punt()
    sprites = GAME / 'sprites'

    return {
        PIECES / 'boats/pd-ferry.png': image(ferry()[0]),
        PIECES / 'boats/pd-longboat.png': image(raiders),
        PIECES / 'boats/pd-longboat-wreck.png': image(broken(raiders, 66)),
        PIECES / 'boats/pd-punt.png': image(small),
        PIECES / 'boats/pd-punt-wreck.png': image(broken(small, 58)),
        PIECES / 'lake/pd-stage-near.png': image(near_stage()),
        PIECES / 'lake/pd-stage-far.png': image(side_by_side(*[far_stage(i) for i in range(4)])),
        sprites / 'lake/pd-bridge.png': image(bridge_sheet()),
        sprites / 'lake/pd-wake.png': wake(),
        sprites / 'lake/pd-fish.png': fish(),
        sprites / 'lake/pd-egret.png': egret(),
        sprites / 'fx/siltSplash.png': splash(),
        'dress/bridge-post-near.png': image(near_post()),
        'dress/bridge-post-far.png': image(far_post()),
    }


def kept(picture, path):
    out = BACKDROPS / path
    out.parent.mkdir(parents=True, exist_ok=True)
    indexed(picture).save(out, optimize=True)

    return out


def main():
    made = pictures()
    for path, picture in made.items():
        print(kept(picture, path).name, *picture.size)

    if len(sys.argv) > 1:
        shown = [picture for picture in made.values() if picture.width < 700]
        shown.append(image(whole()))
        bridge = np.asarray(made[GAME / 'sprites/lake/pd-bridge.png'])
        shown += [image(bridge[:, place * 528 : (place + 1) * 528]) for place in range(4)]
        sheet(shown, sys.argv[1], 3, 2)


if __name__ == '__main__':
    main()
