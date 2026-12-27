"""The two small lamps on the steps right of the water gate, and what the pool shows of them. The lamps are the oil lamp of
`pk_shared_flames.py` (`build/rework/old/wall/oil-lamp`) in the clay of the two big jars (`step-lamp`); their strokes are the lower ones
under the cups of `gal-last-tower` (`gleam-step-a`, `-b`), a tone less bright, as each is only one flame.

    ~/flux3-env/bin/python pk_hall_painted_steps.py
"""
import numpy as np
from PIL import Image

from pk_hall_painted_court_path import PATH
from pk_hall_painted_light import FRAMES, GOLD_ROCKS, rocked
from pk_hall_painted_shown import CUPS, in_the_paths_colours, strokes
from pk_shared_flames import LAMPS
from pk_sheet import onto
from pk_wall_painted_cut import flip, solid
from pk_wall_painted_save import save

# what each tone of the lamp is here: its blue-black outline, then its clay from dark to light. The flame stays
CLAY = {(35, 40, 46): (38, 25, 20), (58, 38, 32): (56, 34, 25), (116, 57, 42): (78, 46, 31), (176, 92, 52): (116, 69, 41),
        (216, 138, 76): (158, 101, 58)}
# rows of the strokes under the cups, whether they are turned over, the offset of their middle and the first row here
GLEAMS = {'gleam-step-a': (slice(4, 14), True, 1224, 199), 'gleam-step-b': (slice(8, 14), False, 1240, 200)}


def lamp(beat):
    art = np.array(Image.open(LAMPS / f'oil-lamp-{beat}.png').convert('RGBA')).astype(float)
    for old, new in CLAY.items():
        art[(art[..., :3] == old).all(-1), :3] = new

    return art


def gleam(rows, turned):
    scene, box, lighter = CUPS
    whole = in_the_paths_colours(strokes(box, lighter, scene))
    dimmer = {tuple(tone): low for tone, low in zip(PATH[1:], PATH)}
    for row, column in np.argwhere(solid(whole)):
        whole[row, column, :3] = dimmer.get(tuple(whole[row, column, :3]), PATH[0])
    part = whole[rows]

    return flip(part) if turned else part


def main():
    for beat in range(3):
        save(f'step-lamp-{beat}', lamp(beat), 12, 'gallery')
    for name, (rows, turned, middle, top) in GLEAMS.items():
        part = gleam(rows, turned)
        for frame in range(FRAMES):
            save(f'{name}-{frame}', one := onto(rocked(part, frame, GOLD_ROCKS), np.array(PATH, float)), len(PATH), 'gallery')
        print(f"{{ piece: '{name}', at: {middle}, rise: {184 - top - len(one) / 2:g} }},")


if __name__ == '__main__':
    main()
