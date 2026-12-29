"""The small animals and what falls and floats about them, out of paintings (pb_life_cut.py): the day's go onto
four sheets and the caves' onto one, and the user's Pixelize makes each sheet's pixels and its one small set of
colours in one go.

    cd concepts/stages/phnom-banan/scripts && ~/flux3-env/bin/python -B pb_life.py [look-folder]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

import pb_life_caves
import pb_life_day
import pb_one_sheet
from pb_art import save
from pb_true_pixels import chosen_from, lone_share, nearest, oklab, settled, swatch, weighed_of

pb_one_sheet.AGENT = {'PIXELIZE_AGENT': 'Small animals'}
SHEETS = {
    'life-day': (lambda: pb_life_day.motions('near'), 40), 'life-low': (lambda: pb_life_day.motions('low'), 36),
    'life-far': (lambda: pb_life_day.motions('far'), 20),
    'life-wall': (lambda: pb_life_day.motions('wall'), 8),
    'life-caves': (pb_life_caves.motions, 26),
}
MOST = 14
# at this size a pixel alone is grain sooner than a glint
GRAIN = 0.3
SINGLE = ('lying', 'boat-mat', 'boat-fish', '-dive', 'bat-waking', 'macaque-leap')


def solid_of(picture):
    values = np.asarray(picture)

    return values[values[..., 3] > 0][:, :3]


def redrawn(values, colours, grain):
    solid, inks = values[..., 3] > 0, oklab(colours)
    index = np.full(solid.shape, -1)
    index[solid] = nearest(oklab(values[solid][:, :3]), inks)
    values[solid, :3] = colours[settled(index, inks, grain)][solid]

    return values


def few(frames):
    """a motion's frames in the few of the sheet's colours it needs, and no loose pixels"""
    values = [np.asarray(frame).copy() for frame in frames]
    colours = chosen_from(*weighed_of(values), MOST).astype(np.uint8)

    return [Image.fromarray(redrawn(each, colours, GRAIN)) for each in values]


def tight(frames):
    """the clear rows and columns that all the frames of a motion share, cut off"""
    boxes = [frame.getchannel('A').getbbox() for frame in frames]
    left, top, right, bottom = (pick(edges) for pick, edges in zip((min, min, max, max), zip(*boxes)))

    return [frame.crop((left, top, right, bottom)) for frame in frames]


def made(name):
    motions_of, colours = SHEETS[name]
    motions = motions_of()
    parts = [frame for frames in motions.values() for frame in frames]
    pictures = pb_one_sheet.pixelized(name, parts, colours)
    swatch(np.unique(np.concatenate([solid_of(picture) for picture in pictures]), axis=0), name)
    out, start = {}, 0
    for motion, frames in motions.items():
        done = tight(few(pictures[start:start + len(frames)]))
        start += len(frames)
        for i, picture in enumerate(done):
            out[motion if motion.endswith(SINGLE) else f'{motion}-{i}'] = picture

    if 'bat-waking' in out:
        burst = pb_life_caves.scatter(out.pop('bat-waking'), [out[f'fx/air-bat-{i}'] for i in range(6)])
        out |= {f'dress/bat-burst-{i}': picture for i, picture in enumerate(burst)}

    return out


def main(folder):
    for name in SHEETS:
        pictures = made(name)
        for path, picture in pictures.items():
            save(picture, f'{Path(folder).resolve() / path}.png' if folder else f'{path}.png')
        alone = np.mean([lone_share(np.asarray(picture).astype(int)) for picture in pictures.values()])
        most = max(len(np.unique(solid_of(picture), axis=0)) for picture in pictures.values())
        print(f'{name}: {len(pictures)} pictures, at most {most} colours in one, {alone:.1%} of the pixels alone')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
