"""The islets the old moat has silted up over fallen blocks, nearer than the causeway's ruins and further than
the rafts: each with a great tree whose crown fills the sky over the ride, reeds and lotus at its foot,
the water ringing it white and giving it back dark. None stands by the far landing: there the round tower is seen whole.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_isles.py      raft-isles, raft-pods-held, raft-pods.png
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_art import onto, save
from sp_layers_west_kit import FOLDER, hazed, image, rgba, toned
from sp_layers_west_moat import SKY
from sp_zone_raft_boats import dress, footless
from sp_zone_raft_groves import bladed
from sp_zone_raft_mass import mass, topped
from sp_zone_raft_plants import arum, bent_reeds
from sp_zone_raft_pods import let_swing
from sp_zone_raft_stones import lit_stones
from sp_zone_raft_tones import standing_tones
from sp_zone_raft_trees import KAPOK, grown, pods
from sp_zone_raft_wet import solidified

WIDTH, HEIGHT = 690, 216
# the water's line at this depth, between the ruins' (179) and the lake's (186)
WATER = 183


def unrimmed(piece):
    # the rose line round a tree's leaves and boughs takes the colour of the paint inside it
    values = rgba(piece)
    red, green, blue = (values[..., i] for i in range(3))
    solid = values[..., 3] > 0
    rim = solid & ~ndimage.binary_erosion(solid, iterations=2)
    stained = rim & (red > green + 6) & (blue > green - 22)
    _, (rows, columns) = ndimage.distance_transform_edt(~(solid & ~stained), return_indices=True)
    values[stained] = values[rows, columns][stained]

    return image(values)


# each palm's trunk: its first column, and the row its painted collar of shade stopped on, ruled straight across
COLLARS = [(23, 85), (37, 66), (62, 86)]


def slanted(palms):
    # the shade of the dead fans runs out aslant down each trunk, longest on the side away from the sun
    values = rgba(palms)
    for left, row in COLLARS:
        for column, (start, gap) in enumerate(((-6, 0), (4, 9), (11, 16), (17, 0))):
            x = left + column
            for y in range(row - 7, row + 19):
                shaded = y < row + start or gap and row + gap <= y < row + gap + 3
                source = values[row - 3 - (y % 3) if shaded else row + 20 + (y + column) % 5, x]
                if values[y, x, 3] and source[3] and shaded != (y < row):
                    values[y, x] = source

    return image(values)


def great_palms():
    # the middle of each crown, where its fans come from
    return bladed(slanted(unrimmed(footless(dress('palms'), 2))), [(25, 48), (39, 26), (63, 47)])


# (x of its middle, width, rise over the water, seed); then what stands on it: (a dress piece's name or a
# picture drawn for its place, x, rows sunk into it)
ISLES = [
    ((300, 136, 15, 2), [(bent_reeds(30, -11, 21), 246, 6), (grown(KAPOK), 310, 7), ('fo-grass-tall', 344, 5), ('mo-lotus', 362, 3)]),
    ((585, 150, 17, 5), [(great_palms(), 538, 7), ('mo-grass', 600, 4), (pods(), 618, 8), (arum(24, 23, 7), 650, 7)]),
]


def outline(x, width, rise, seed):
    # a low hump of silt over fallen blocks: a flat crown, a step or two where a block shows, ragged ends
    solid = np.zeros((HEIGHT, WIDTH), bool)
    rng = np.random.default_rng(seed)
    columns = np.arange(x - width // 2, x + width // 2)
    shoulder = np.clip(1 - np.abs((columns - x) / (width / 2)) ** 3, 0, 1)
    steps = np.repeat(rng.integers(-2, 3, len(columns) // 9 + 1), 9)[: len(columns)]
    tops = WATER - np.round(rise * shoulder ** 0.5) - steps * (shoulder > 0.4)
    for column, top in zip(columns, tops):
        solid[int(top):WATER + 2, column] = True

    return solid


def standing(picture, items, foot):
    for name, x, sunk in items:
        piece = unrimmed(footless(dress(name), 2) if isinstance(name, str) else name)
        picture.alpha_composite(piece, (x - piece.width // 2, foot + sunk + 1 - piece.height))


def lapped(values, solids):
    # under its foot the water gives the islet back in short dashes of its own teal, no two rows alike; the foam that
    # moves along it is a flow of its own (sp_zone_raft_lap.py)
    rng = np.random.default_rng(8)
    for solid in solids:
        columns = np.where(solid[WATER])[0]
        for down in range(1, 5):
            x = columns[0] - int(rng.integers(0, 5))
            while x < columns[-1] + 4:
                long, gap = int(rng.integers(4, 13)), int(rng.integers(1, 3 + down * 3))
                source = values[WATER - down * 2, x:x + long]
                seen = source[:, 3] > 0
                target = values[WATER + down, x:x + long]
                target[seen, :3] = source[seen, :3] * 0.4 + np.array((52.0, 108.0, 112.0)) * 0.6
                target[seen, 3] = 255
                x += long + gap

    return values


def isles():
    picture = Image.new('RGBA', (WIDTH, HEIGHT))
    solids = [outline(x, width, rise, seed) for (x, width, rise, seed), _ in ISLES]
    for solid, ((x, width, rise, seed), items) in zip(solids, ISLES):
        islet = topped(lit_stones(mass(solid, np.zeros_like(solid), seed=seed), solid), solid, seed=seed)
        picture.alpha_composite(islet)
        standing(picture, items, WATER - rise + 2)

    values = rgba(toned(hazed(picture, SKY, 0.04), 0.92, 1.25))
    values[WATER + 1:] = 0
    values = lapped(values, solids)

    return image(values)


if __name__ == '__main__':
    done = let_swing(onto(solidified(isles()), standing_tones('raft-isles', 'raft-pods', 'raft-pods-held')))
    save(done, f'{FOLDER}/raft-isles.png')
    print('raft-isles', done.size)
