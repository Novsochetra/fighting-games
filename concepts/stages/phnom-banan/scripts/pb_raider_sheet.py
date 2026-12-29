"""Puts a raider's poses (pb_raider_poses.py) through the user's Pixelize and stands them in the cells of his sheet,
assets/sprites/enemies/<name>.png: whole pixels only, no colour but Pixelize's, no pixel left alone that is grain."""
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image

from pb_art import GAME, trimmed
from pb_one_sheet import pixelized
from pb_raider_poses import AGENT, INKS, SPOTS
from pb_true_pixels import lone_share, nearest, oklab, settled, swatch, weighed_of

# where his feet stand on the frame: the column under his hips and the last row of his soles
FEET = (72, 92)
TALL = 96
# asked for a raider's sixteen at once, Pixelize gives them all to his skin and leather, and the red of a cloth and the
# steel go: it is asked for more, and the sixteen are chosen out of its own, a strong colour counting for more
WIDER = 48
# under one, a colour of few pixels counts for more than its size: a leaf, a glint
RARE = 0.5
# a lone pixel nearer than this to a neighbour's colour is grain; one further off is an eye, a glint, a check of red cloth
GRAIN = 0.2


@dataclass(frozen=True)
class Frame:
    """One frame of a row: the pose, how far ahead of his place and over the ground he is, and how many pixels all of him
    over the row `waist` has sunk onto his hips."""
    pose: str
    ahead: int = 0
    lift: int = 0
    sunk: int = 0


@dataclass(frozen=True)
class Small:
    picture: Image.Image
    # the feet point, from the picture's own corner
    before: int
    over: int


def drawn_small(name, poses, accent):
    on_grid = {key: pose.on_grid() for key, pose in poses.items()}
    parts = [(picture, size) for picture, size, _ in on_grid.values()]
    done = pixelized(name, parts, WIDER, SPOTS, AGENT)
    inks = sixteen(*weighed_of([np.asarray(picture) for picture in done]), accent)
    before = np.mean([lone_share(np.asarray(picture).astype(int)) for picture in done])
    cleaned = [in_inks(picture, inks) for picture in done]
    after = np.mean([lone_share(np.asarray(picture).astype(int)) for picture in cleaned])
    print(f'{name}: {len(poses)} pictures, {len(inks)} colours, alone {before:.1%} from Pixelize, {after:.1%} cleaned')

    return {key: Small(picture, *spot) for key, picture, (_, _, spot) in zip(poses, cleaned, on_grid.values())}, inks


def sixteen(colours, weight, accent):
    """Pixelize's colours without those the eye misses least: one at a time the colour goes that is nearest to another and
    least used, and the other takes its share. The one nearest to `accent` stays."""
    lab, weight = oklab(colours), weight.astype(float)
    if accent:
        weight[((lab - oklab(np.array([accent]))) ** 2).sum(-1).argmin()] = np.inf

    kept = list(range(len(colours)))
    while len(kept) > INKS:
        away = ((lab[kept][:, None] - lab[kept][None]) ** 2).sum(-1)
        np.fill_diagonal(away, np.inf)
        loss = away.min(1) * weight[kept] ** RARE
        gone = loss.argmin()
        weight[kept[away[gone].argmin()]] += weight[kept[gone]]
        del kept[gone]

    return colours[kept].astype(np.uint8)


def in_inks(picture, inks):
    values = np.asarray(picture).copy()
    solid = values[..., 3] > 0
    index = np.full(solid.shape, -1)
    lab = oklab(inks)
    index[solid] = nearest(oklab(values[solid][:, :3]), lab)
    values[solid, :3] = inks[settled(index, lab, GRAIN, 3)][solid]
    values[~solid] = 0

    return Image.fromarray(values)


def sunk(picture, by, waist):
    """All of him over the row `waist` moved down by whole pixels, or up, where the row at his waist is drawn out."""
    if not by:
        return picture

    out = picture.copy()
    over = picture.crop((0, 0, picture.width, waist - max(by, 0)))
    out.paste((0, 0, 0, 0), (0, 0, picture.width, waist))
    for row in range(waist + by, waist):
        out.paste(picture.crop((0, waist, picture.width, waist + 1)), (0, row))
    out.paste(over, (0, by))

    return out


def cell(small, frame, width, waist):
    out = Image.new('RGBA', (width, TALL))
    picture = small.picture
    if frame.sunk:
        picture = sunk(picture, frame.sunk, small.over - waist)

    foot = picture.getchannel('A').getbbox()[3]
    spot = FEET[0] - small.before + frame.ahead, FEET[1] + 1 - foot - frame.lift
    box = trimmed(picture)
    left, top = spot[0] + picture.getchannel('A').getbbox()[0], spot[1] + picture.getchannel('A').getbbox()[1]
    if min(left, top) < 1 or left + box.width > width - 1 or top + box.height > TALL - 1:
        raise SystemExit(f'{frame} reaches out of his cell: {left}, {top}, {left + box.width}, {top + box.height}')

    out.alpha_composite(picture, (max(spot[0], 0), max(spot[1], 0)), (max(-spot[0], 0), max(-spot[1], 0)))

    return out


def indexed(sheet, inks):
    """An indexed PNG, its first colour clear, as the packer keeps them."""
    values = np.asarray(sheet)
    solid = values[..., 3] > 0
    index = np.zeros(solid.shape, np.uint8)
    index[solid] = nearest(oklab(values[solid][:, :3]), oklab(inks)) + 1
    image = Image.fromarray(index, 'P')
    palette = [0, 0, 0, *(int(channel) for ink in inks for channel in ink)]
    image.putpalette(palette + [0] * (768 - len(palette)))

    return image


def write(name, poses, rows, *, width, waist, accent=None):
    """`rows` in the order the game's table lists them (src/data/enemies/phnom-banan-sheets.js); `waist` is how many
    pixels his sash is over the ground; `accent` a colour of his that a few pixels wear and that must not go."""
    small, inks = drawn_small(name, poses, accent)
    sheet = Image.new('RGBA', (width * max(map(len, rows.values())), TALL * len(rows)))
    for y, row in enumerate(rows.values()):
        for x, frame in enumerate(row):
            sheet.alpha_composite(cell(small[frame.pose], frame, width, waist), (x * width, y * TALL))

    looking = '--look' in sys.argv
    folder = Path(sys.argv[sys.argv.index('--look') + 1]) if looking else GAME / 'sprites/enemies'
    indexed(sheet, inks).save(folder / f'{name}.png', transparency=0, optimize=True)
    if not looking:
        swatch(inks[np.argsort(oklab(inks)[:, 0])], name)

    unused = set(poses) - {frame.pose for row in rows.values() for frame in row}
    print(name, sheet.size, 'unused poses:', ', '.join(unused) or 'none')
