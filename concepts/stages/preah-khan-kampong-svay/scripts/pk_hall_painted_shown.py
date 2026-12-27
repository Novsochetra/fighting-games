"""What the pools show of the lights of the landing, the court and the last tower: the strokes under the lamp of `gal-landing`
(`gleam-drain`) and those of the sunset under the great arch of `gal-court` (`gleam-arch`), each in four frames that rock as the gold
before the split does (`_light`). Those under the cups of the last tower shimmer by themselves (`pk_pixellab_light.py`).

    ~/flux3-env/bin/python pk_hall_painted_shown.py
"""
import numpy as np

from pk_hall_painted_court_path import PATH
from pk_hall_painted_light import FRAMES, GOLD_ROCKS, rocked, strokes
from pk_wall_painted_cut import LUMA, solid
from pk_wall_painted_save import save

# each: the painting, the box of its strokes with their brightest column in the middle, how much lighter than the water between
# them they are; then the offset that column stands at here, and the row its first one is
SHOWN = {
    'gleam-drain': ('gal-landing', (87, 191, 111, 211), 14, 75, 198),
    'gleam-arch': ('gal-court', (121, 197, 169, 213), 20, 757, 198),
}
# the strokes under the cups of the last tower in its painting, for the small lamps on the steps (`_steps`)
CUPS = ('gal-last-tower', (188, 199, 212, 215), 20)
# where the light of a stroke goes from one of the path's colours to the next: shares of all its pixels
SHARES = (0.3, 0.66, 0.9)


def in_the_paths_colours(piece):
    """As dark brown as the pools are here, the paintings' red strokes would stand out of them."""
    on = solid(piece)
    light = piece[on][:, :3] @ LUMA
    out = piece.copy()
    out[on, :3] = np.array(PATH, float)[np.searchsorted(np.quantile(light, SHARES), light)]

    return out


def main():
    for name, (scene, box, lighter, middle, row) in SHOWN.items():
        whole = in_the_paths_colours(strokes(box, lighter, scene))
        for frame in range(FRAMES):
            save(f'{name}-{frame}', one := rocked(whole, frame, GOLD_ROCKS), len(PATH), 'gallery')
        height, width = one.shape[:2]
        print(f"{{ piece: '{name}', at: {middle}, rise: {184 - row - height / 2:g} }},  {width} x {height}, rows {row} to {row + height}")


if __name__ == '__main__':
    main()
