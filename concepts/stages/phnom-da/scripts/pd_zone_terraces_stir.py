"""What the wind stirs on the Brick Terraces, each in four frames of its own art: the old frangipani by the hoist,
the young one's crown, roots and cloth. Every picture bends from where it is held, its loose ends the most, each clump
a little after its neighbour."""
import numpy as np
from PIL import Image

from pd_art import grown, home, labelled
from pd_kit_matter import noise
from pd_zone_terraces_boughs import old_tree
from pd_zone_terraces_camp import camp_wall
from pd_zone_terraces_gate import gate

FRAMES = 4


def dress(name):
    return Image.open(home(f'dress/{name}.png')).convert('RGBA')


def bent(picture, across, down, still=None):
    """Each pixel taken from `across` and `down` away, in whole pixels; `still` stays as it was."""
    pixels = np.asarray(picture)
    height, width = pixels.shape[:2]
    rows, columns = np.mgrid[0:height, 0:width]
    from_row = rows - np.round(down).astype(int)
    from_x = columns - np.round(across).astype(int)
    inside = (from_row >= 0) & (from_row < height) & (from_x >= 0) & (from_x < width)
    out = np.zeros_like(pixels)
    out[inside] = pixels[from_row[inside], from_x[inside]]
    if still is not None:
        out[still] = pixels[still]

    return Image.fromarray(out)


def beat(frame, late=0.0):
    return np.sin(2 * np.pi * (frame / FRAMES + late))


def clumps(size, lattice, seed):
    """How late each clump of leaves is, in turns: whole clumps, never pixel by pixel."""
    late = noise((max(size[0], 16), max(size[1], 16)), lattice, seed)[:size[1], :size[0]]

    return np.round(late * 3) / 12


def crown(picture, frame, held, reach, seed=3):
    """A tree: its crown leans and nods over row `held`, which stays; its trunk never moves."""
    size = picture.size
    rows = np.mgrid[0:size[1], 0:size[0]][0]
    weight = np.clip((held - rows) / held, 0, 1) ** 0.8 * reach
    late = clumps(size, (15, 13), seed)

    return bent(picture, weight * beat(frame, late), weight * 0.55 * beat(frame, late + 0.2), rows >= held)


def hung(picture, frame, reach, late=0.0):
    """Roots, a vine: held at its top, swinging further the lower it goes."""
    size = picture.size
    rows, columns = np.mgrid[0:size[1], 0:size[0]]
    weight = (rows / size[1]) ** 1.6 * reach

    return bent(picture, weight * beat(frame, late + np.round(columns / 12) / 14), np.zeros(rows.shape))


def whole(picture):
    """Only what holds together: the bits of root that lie loose about it hang from nothing."""
    pixels = np.asarray(picture).copy()
    labels, count = labelled(grown(pixels[..., 3] > 0, 1))
    sizes = [((labels == label) & (pixels[..., 3] > 0)).sum() for label in range(1, count + 1)]
    pixels[labels != int(np.argmax(sizes)) + 1] = 0

    return Image.fromarray(pixels)


def tarp(frame):
    """The raiders' tarp, tied by its upper hem: its foot lifts and falls, its lit folds run along it."""
    pixels = np.asarray(dress('hide-tarp-wall')).copy()
    rows, columns = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    pixels[~(is_cloth(pixels) & (rows < 34))] = 0
    creased(pixels, rows, columns)
    weight = np.clip((rows - 6) / 22, 0, 1) * np.clip((columns - 14) / 20, 0, 1)
    lift = np.round(weight * 1.9 * beat(frame, columns / 60)).astype(int)
    side = np.round(weight * 1.1 * beat(frame, 0.25 + rows / 50)).astype(int)
    moved = np.asarray(bent(Image.fromarray(pixels), side, lift)).copy()
    fold = np.sin(columns / 4.2 - rows / 9 - frame * np.pi / 2)
    lit = (moved[..., 3] > 0) & (fold > 0.86) & (weight > 0.12)
    moved[lit, :3] = np.minimum(moved[lit, :3].astype(int) + 22, 235)

    return Image.fromarray(moved)


# a crease from each tie down to the far corner of the hem: [from column, from row, to column, to row]
CREASES = ((19, 8, 36, 30), (37, 8, 33, 23), (18, 9, 22, 17))


def creased(pixels, rows, columns):
    """The painting's pale nicks and the sag between them would look out of the cloth like a face: plain cloth
    there, and creases that pull from its ties."""
    cloth = pixels[..., 3] > 0
    light = pixels[..., :3].astype(int).sum(-1)
    plain = np.median(pixels[cloth & (rows > 8)][:, :3], axis=0)
    odd = cloth & (rows > 3) & (np.abs(light - plain.sum()) > 26) & (columns > 17) & (columns < 38)
    pixels[odd, :3] = plain
    for x, row, to_x, to_row in CREASES:
        for step in range(to_row - row):
            column = round(x + (to_x - x) * (step / (to_row - row)) ** 1.3)
            if cloth[row + step, column] and cloth[row + step, column + 1]:
                pixels[row + step, column, :3] = np.minimum(plain * 1.22 + 6, 235)
                pixels[row + step, column + 1, :3] = plain * 0.72


def is_cloth(pixels):
    """The grey of it, and the lone dark pixels its folds are drawn with."""
    rgb = pixels[..., :3].astype(int)
    grey = (pixels[..., 3] > 0) & (rgb.max(-1) - rgb.min(-1) < 34) & (rgb.sum(-1) > 150)
    around = sum(np.roll(grey, by, axis).astype(int) for by in (1, -1) for axis in (0, 1))
    cloth = grey | (around >= 3)
    labels, count = labelled(cloth)

    # one sheet: what else is grey is the weeds that grew on the stump
    return labels == 1 + int(np.argmax([(labels == label).sum() for label in range(1, count + 1)]))


# a frangipani drops its flowers whole: open, tilted, on edge, tilted the other way
FLOWER = (('.w.w.', 'wwyww', '.wyw.', 'ws.sw'), ('..ww.', 'wyww.', '.wyws', '..ws.'), ('.....', '.www.', 'wyyws', '..s..'), ('.ww..', '.wwyw', 'swyw.', '.sw..'))
INKS = {'w': (253, 246, 224), 'y': (240, 190, 84), 's': (206, 190, 150)}
# [across, row] of each flower of a tile that runs down for ever, and how far through its turn it starts
FALLING = ((6, 12, 0), (27, 45, 2), (14, 82, 3), (31, 108, 1))


def flowers(frame, wide=40, tall=128):
    """Flowers on their way down: the tile falls, and in it each of them turns over and slips aside."""
    out = np.zeros((tall, wide, 4), np.uint8)
    for x, row, start in FALLING:
        turn = (frame + start) % FRAMES
        slip = (0, 2, 3, 1)[turn]
        for down, line in enumerate(FLOWER[turn]):
            for across, mark in enumerate(line):
                if mark != '.':
                    out[row + down, x + slip + across] = (*INKS[mark], 255)

    return Image.fromarray(out)


ROOTS = {3: 'terrace-roots-3'}


def stirred():
    out = {}
    for frame in range(FRAMES):
        out[f'old-tree-{frame}'] = old_tree(frame)
        out[f'frangipani-{frame}'] = crown(dress('terrace-frangipani-0-0'), frame, 50, 2.0)
        out[f'flowers-{frame}'] = flowers(frame)
        out[f'camp-wall-{frame}'] = camp_wall(tarp(frame))
        out[f'gate-{frame}'] = gate(frame)
        for i, name in ROOTS.items():
            out[f'roots-{i}-{frame}'] = hung(whole(dress(name)), frame, 1.6, i / 3)

    return out
